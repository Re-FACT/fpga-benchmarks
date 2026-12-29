#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
"""Run design directories through Xilinx ISE on one device and write results.csv.

    run_ise.py --device xc6slx45-csg324-3 --out DIR [options] PATH...

A PATH is a design directory (it has a design.json) or a directory that holds some, such as a
suite. Every design gets a copy of its files and its own ISE run below DIR/designs/; the design
directory itself is not written. Needs Python 3.8 and no packages.
"""

import argparse
import concurrent.futures
import csv
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEMORIES = HERE / "vtr_memories.v"

COLUMNS = [
    "suite", "name", "top", "device", "status", "stage", "reason", "io_buffers",
    "luts", "luts_avail", "ffs", "ffs_avail", "slices", "slices_avail",
    "bram_large", "bram_large_avail", "bram_small", "bram_small_avail",
    "dsp", "dsp_avail", "io", "io_avail",
    "fmax_mhz", "min_period_ns", "setup_wns_ns", "hold_wns_ns", "clocks",
    "runtime_s", "peak_rss_mb", "netlist",
]

# The lines of a map report (and of the utilization summary of XST) for each resource
RESOURCES = {
    "luts": r"Number of Slice LUTs",
    "ffs": r"Number of Slice Registers",
    "slices": r"Number of occupied Slices",
    "bram_large": r"Number of (?:RAMB16BWERs|RAMB36E1(?:/FIFO36E1)?s?|RAMB36/FIFO\w*)",
    "bram_small": r"Number of (?:RAMB8BWERs|RAMB18E1(?:/FIFO18E1)?s?)",
    "dsp": r"Number of (?:DSP48A1s|DSP48E1s|DSP48s)",
    "io": r"Number of bonded IOBs",
}


class Stop(Exception):
    """The end of the run of one design: a status other than passed, and why"""

    def __init__(self, status, reason):
        super().__init__(reason)
        self.status, self.reason = status, reason


def find_designs(paths):
    found = []
    for path in map(Path, paths):
        if (path / "design.json").is_file():
            found.append(path.resolve())
            continue
        inside = sorted(p.parent.resolve() for p in path.rglob("design.json"))
        if not inside:
            sys.exit("error: no design directory in %s" % path)
        found.extend(inside)
    return list(dict.fromkeys(found))


def ise_environment(settings):
    """The environment of the ISE tools: the one of settings64.sh, else the one of the caller"""
    env = dict(os.environ)
    if settings:
        out = subprocess.run(
            ["bash", "-c", 's="$1"; set --; source "$s" >/dev/null && env -0', "bash", settings],
            stdout=subprocess.PIPE, check=True).stdout
        env = dict(item.split("=", 1) for item in out.decode().split("\0") if "=" in item)
    if not shutil.which("xst", path=env.get("PATH")):
        sys.exit("error: xst is not on PATH: give --settings .../ISE_DS/settings64.sh")
    return env


RUNNING = set()  # the process groups of the tools that run now


def stop_tools(signum, frame):
    """Ctrl-C or kill: the tools are in process groups of their own, so end them here"""
    for pid in list(RUNNING):
        try:
            os.killpg(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    os._exit(128 + signum)


class Tools:
    """Runs the ISE tools of one design, with a time limit, and adds up time and memory"""

    def __init__(self, work, env, timeout):
        self.work, self.env = work, env
        self.deadline = time.monotonic() + timeout
        self.start = time.monotonic()
        self.peak_kb = 0

    def run(self, stage, args):
        log = self.work / (stage + ".log")
        with open(log, "w") as stream:
            process = subprocess.Popen(args, cwd=str(self.work), env=self.env, stdout=stream,
                                       stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                       start_new_session=True)
            expired = threading.Event()

            def kill():
                expired.set()
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass

            timer = threading.Timer(max(0.0, self.deadline - time.monotonic()), kill)
            timer.start()
            RUNNING.add(process.pid)
            try:
                _, status, usage = os.wait4(process.pid, 0)
            finally:
                timer.cancel()
                RUNNING.discard(process.pid)
            process.returncode = status
        self.peak_kb = max(self.peak_kb, usage.ru_maxrss)
        if expired.is_set():
            raise Stop("timeout", "time limit reached")
        text = log.read_text(errors="replace")
        if status != 0:
            errors = [line.strip() for line in text.splitlines() if line.startswith("ERROR:")]
            raise Stop("failed", errors[0] if errors else "%s failed, see %s" % (stage, log))
        return text


def substitute(text, variables):
    def value(match):
        if match.group(1) not in variables:
            raise Stop("failed", "the SDC uses $%s, which the design does not declare"
                       % match.group(1))
        return str(variables[match.group(1)])

    return re.sub(r"(?<!\\)\$([A-Za-z_]\w*)", value, text)


def read_clocks(source, manifest, overrides):
    """(port, period in ns) of each create_clock of the SDC files of the implementation"""
    variables = {name: entry["default"]
                 for name, entry in manifest.get("design_constraints", {}).items()}
    variables.update({k: v for k, v in overrides.items() if k in variables})
    clocks = []
    for entry in manifest["files"]:
        if entry["type"] != "sdc" or entry.get("stage") == "synthesis":
            continue
        text = substitute((source / entry["path"]).read_text(), variables)
        for line in text.replace("\\\n", " ").splitlines():
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
            match = re.match(
                r"create_clock\s+(?:-name\s+\S+\s+)?-period\s+([\d.]+)\s+(?:-name\s+\S+\s+)?"
                r"(?:\[\s*get_ports\s+)?\{?([A-Za-z_]\w*)\}?\s*\]?$", line)
            if not match:
                raise Stop("failed", "SDC line that this script cannot translate: " + line)
            clocks.append((match.group(2), float(match.group(1))))
    return clocks


def write_ucf(path, clocks):
    lines = []
    for port, period in clocks:
        lines.append('NET "%s" TNM_NET = "%s";' % (port, port))
        lines.append('TIMESPEC "TS_%s" = PERIOD "%s" %g ns HIGH 50%%;' % (port, port, period))
    path.write_text("\n".join(lines) + "\n")


def language(entry):
    if "language" in entry:
        return entry["language"]
    suffix = Path(entry["path"]).suffix.lower()
    return {".v": "verilog", ".sv": "systemverilog"}.get(suffix, "vhdl")


def write_project(work, manifest):
    """project.prj: the RTL files in the order of the manifest"""
    lines, verilog = [], []
    for entry in manifest["files"]:
        if entry["type"] != "rtl":
            continue
        kind = language(entry)
        if kind == "systemverilog":
            raise Stop("skipped", "XST does not read SystemVerilog: " + entry["path"])
        lines.append('%s work "src/%s"' % (kind, entry["path"]))
        if kind == "verilog":
            verilog.append(work / "src" / entry["path"])
    if not lines:
        raise Stop("skipped", "no RTL file")
    text = "\n".join(p.read_text(errors="replace") for p in verilog)
    used = re.search(r"^\s*(single|dual)_port_ram\b", text, re.M)
    if used and not re.search(r"^\s*module\s+(single|dual)_port_ram\b", text, re.M):
        shutil.copy(str(MEMORIES), str(work / MEMORIES.name))
        lines.append('verilog work "%s"' % MEMORIES.name)
    (work / "project.prj").write_text("\n".join(lines) + "\n")


def write_xst(work, manifest, device, iobuf):
    rtl = manifest.get("rtl", {})
    options = [
        "run", "-ifn project.prj", "-ifmt mixed", "-ofn design", "-ofmt NGC",
        "-p " + device, "-top " + manifest["top"], "-opt_mode Speed", "-opt_level 1",
        "-iobuf " + ("YES" if iobuf else "NO"),
    ]
    if rtl.get("include_dirs"):
        options.append("-vlgincdir {%s}" % " ".join('"src/%s"' % d for d in rtl["include_dirs"]))
    if rtl.get("defines"):
        options.append("-define {%s}" % " ".join(
            "%s=%s" % (k, v) if str(v) else k for k, v in rtl["defines"].items()))
    (work / "design.xst").write_text("\n".join(options) + "\n")


def resources(report, row):
    for column, label in RESOURCES.items():
        match = re.search(label + r":\s+([\d,]+)\s+out of\s+([\d,]+)", report)
        if match:
            row[column] = int(match[1].replace(",", ""))
            row[column + "_avail"] = int(match[2].replace(",", ""))


def block_rams(work, report, row):
    """The block RAMs after synthesis: XST reports one number for both sizes, so count them in
    the netlist. Only the number of large ones on the device is known"""
    netlist = work / "design_synth.v"
    if row.get("netlist") != "yes" or not netlist.is_file():
        return
    text = netlist.read_text(errors="replace")
    for column, cells in (("bram_large", "RAMB16BWER|RAMB36E1"),
                          ("bram_small", "RAMB8BWER|RAMB18E1")):
        row[column] = len(re.findall(r"^\s*(?:%s)\b" % cells, text, re.M))
    total = re.search(r"Number of Block RAM/FIFO:\s+\d+\s+out of\s+(\d+)", report)
    if total:
        row["bram_large_avail"] = int(total[1])


def timing(report, clocks, row):
    """Fmax and worst slacks from the text report of trce"""
    periods, setup, hold, per_clock = [], [], [], []
    blocks = re.split(r"\n(?=Timing constraint:)", report)
    for port, _ in clocks:
        for block in blocks:
            if not block.startswith("Timing constraint: TS_%s = " % port):
                continue
            period = re.search(r"Minimum period(?: is)?:?\s+([\d.]+)ns", block)
            if period and float(period[1]) > 0:
                periods.append(float(period[1]))
                per_clock.append("%s=%.2fMHz" % (port, 1000 / float(period[1])))
            setup += [float(v) for v in re.findall(r"Slack \(setup path\):\s+(-?[\d.]+)ns", block)]
            hold += [float(v) for v in re.findall(r"Slack \(hold path\):\s+(-?[\d.]+)ns", block)]
    if periods:
        row["min_period_ns"] = max(periods)
        row["fmax_mhz"] = round(1000 / max(periods), 2)
        row["clocks"] = ";".join(per_clock)
    if setup:
        row["setup_wns_ns"] = min(setup)
    if hold:
        row["hold_wns_ns"] = min(hold)


def synthesize(tools, work, manifest, device, iobuf):
    write_xst(work, manifest, device, iobuf)
    command = ["xst", "-intstyle", "xflow", "-ifn", "design.xst", "-ofn", "design.syr"]
    # XST puts the utilization summary in its report, not on the console
    tools.run("synthesis", command)
    return (work / "design.syr").read_text(errors="replace")


def stub(cell, netlist, unisims):
    """A black box for a primitive that Yosys does not know, with the ports of the ISE model"""
    source = unisims / (cell + ".v")
    if not source.is_file():
        raise Stop("failed", "no model of the primitive " + cell)
    text = re.sub(r"//[^\n]*|/\*.*?\*/", "", source.read_text(errors="replace"), flags=re.S)
    ports = re.search(r"\bmodule\s+%s\b[^(]*\((.*?)\)\s*;" % cell, text, re.S)
    declared = re.findall(r"^\s*((?:input|output|inout)\b[^;]*;)", text, re.M)
    if not ports or not declared:
        raise Stop("failed", "cannot read the ports of the primitive " + cell)
    parameters = set()
    for block in re.findall(r"^\s*%s\s*#\((.*?)\)\)" % cell, netlist, re.S | re.M):
        parameters.update(re.findall(r"\.(\w+)\s*\(", block + ")"))
    lines = ["(* blackbox *) module %s (%s);" % (cell, ports[1])]
    lines += ["  parameter %s = 0;" % name for name in sorted(parameters)]
    lines += ["  " + line for line in dict.fromkeys(declared)]
    return "\n".join(lines + ["endmodule", ""])


def write_netlists(work, top, options, env):
    """design_synth.v (netgen) and design.blif (Yosys) from the netlist of XST. The BLIF keeps
    the Xilinx primitives as .gate, with their parameters as .param"""
    tools = Tools(work, env, options.timeout)
    tools.run("netgen", ["netgen", "-intstyle", "xflow", "-sim", "-ofmt", "verilog", "-w",
                         "design.ngc", "design_synth.v"])
    netlist = (work / "design_synth.v").read_text(errors="replace")
    # the glbl module at the end is for simulation only, and Yosys cannot read it
    netlist = netlist.split("`ifndef GLBL")[0]
    (work / "blif_input.v").write_text(netlist)
    # Yosys must not load the libraries of ISE
    plain = dict(os.environ)
    plain["LD_LIBRARY_PATH"] = ":".join(
        p for p in plain.get("LD_LIBRARY_PATH", "").split(":") if p and "ISE_DS" not in p)
    tools.env = plain
    unisims = Path(env["XILINX"]) / "verilog" / "src" / "unisims"
    stubs = {}
    while True:
        (work / "stubs.v").write_text("".join(stubs.values()))
        script = ("read_verilog -lib +/xilinx/cells_sim.v +/xilinx/cells_xtra.v; "
                  "read_verilog -lib stubs.v; read_verilog blif_input.v; "
                  "hierarchy -check -top %s; flatten; opt_clean; "
                  "write_blif -gates -param design.blif" % top)
        try:
            tools.run("blif", [options.yosys, "-q", "-p", script])
            return
        except Stop as stop:
            missing = re.search(r"Module `\\?(\w+)' referenced .* is not part of the design",
                                stop.reason)
            if not missing or missing[1] in stubs:
                raise
            stubs[missing[1]] = stub(missing[1], netlist, unisims)


def implement(design, work, row, options, env):
    manifest = json.loads((design / "design.json").read_text())
    row["name"], row["top"] = manifest.get("name", design.name), manifest.get("top")
    shutil.copytree(str(design), str(work / "src"), ignore=shutil.ignore_patterns(".*"))
    write_project(work, manifest)
    clocks = read_clocks(work / "src", manifest, options.set)
    write_ucf(work / "design.ucf", clocks)
    tools = Tools(work, env, options.timeout)
    device = options.device
    try:
        iobuf = options.io_buffers != "no"
        row["stage"] = "synthesis"
        log = synthesize(tools, work, manifest, device, iobuf)
        resources(log, row)
        ports = row.get("io")
        # A design with more ports than the package has pins is run without I/O buffers
        if options.io_buffers == "auto" and row.get("io", 0) > row.get("io_avail", row.get("io", 0)):
            iobuf = False
            log = synthesize(tools, work, manifest, device, iobuf)
        row["io_buffers"] = "yes" if iobuf else "no"
        # right after synthesis, so that a design that does not fit the device has them too
        started = time.monotonic()
        try:
            write_netlists(work, manifest["top"], options, env)
            row["netlist"] = "yes"
        except Stop as stop:
            row["netlist"] = stop.reason.replace(str(work) + "/", "")
        # the conversion is not part of the runtime or of the time limit of the design
        spent = time.monotonic() - started
        tools.start += spent
        tools.deadline += spent
        if options.stage == "synthesis":
            block_rams(work, log, row)
            period = re.search(r"Minimum period:\s+([\d.]+)ns", log)
            if period and float(period[1]) > 0:
                row["min_period_ns"] = float(period[1])
                row["fmax_mhz"] = round(1000 / float(period[1]), 2)
            return
        row["stage"] = "translate"
        tools.run("translate", ["ngdbuild", "-intstyle", "xflow", "-p", device,
                                "-uc", "design.ucf", "design.ngc", "design.ngd"])
        row["stage"] = "map"
        # -u keeps the logic that only unconnected ports use, when there are no I/O buffers
        keep = [] if iobuf else ["-u"]
        tools.run("map", ["map", "-intstyle", "xflow", "-w", "-p", device] + keep +
                  ["-o", "design_map.ncd", "design.ngd", "design.pcf"])
        resources((work / "design_map.mrp").read_text(errors="replace"), row)
        if not iobuf and ports is not None:
            row["io"] = ports  # map sees no bonded IOB without I/O buffers
        row["stage"] = "par"
        tools.run("par", ["par", "-intstyle", "xflow", "-w", "design_map.ncd", "design.ncd",
                          "design.pcf"])
        row["stage"] = "timing"
        tools.run("timing", ["trce", "-intstyle", "xflow", "-v", "3", "-fastpaths", "-o", "design.twr",
                             "design.ncd", "design.pcf"])
        timing((work / "design.twr").read_text(errors="replace"), clocks, row)
        if options.stage == "bitstream":
            row["stage"] = "bitstream"
            tools.run("bitstream", ["bitgen", "-intstyle", "xflow", "-w", "design.ncd",
                                    "design.bit"])
    finally:
        row["runtime_s"] = round(time.monotonic() - tools.start, 1)
        row["peak_rss_mb"] = round(tools.peak_kb / 1024) or None


def inputs_hash(design, options):
    digest = hashlib.sha256()
    digest.update(json.dumps([options.device, options.stage, options.io_buffers,
                              sorted(options.set.items())]).encode())
    files = [p for p in design.rglob("*") if p.is_file() and not any(
        part.startswith(".") for part in p.relative_to(design).parts)]
    for path in sorted(files) + [Path(__file__).resolve(), MEMORIES]:
        digest.update(path.name.encode() + b"\0" + path.read_bytes())
    return digest.hexdigest()


def run_design(design, options, env):
    work = options.out / "designs" / ("%s__%s" % (design.parent.name, design.name))
    saved = work / "row.json"
    digest = inputs_hash(design, options)
    if options.resume and saved.is_file():
        old = json.loads(saved.read_text())
        if old.get("inputs") == digest:
            return old["row"]
    if work.exists():
        shutil.rmtree(str(work))
    work.mkdir(parents=True)
    row = {"suite": design.parent.name, "name": design.name, "device": options.device}
    try:
        implement(design, work, row, options, env)
        row["status"] = "passed"
    except Stop as stop:
        row["status"], row["reason"] = stop.status, stop.reason.replace(str(work) + "/", "")
    except Exception as error:  # one bad design must not stop the run
        row["status"], row["reason"] = "failed", "%s: %s" % (type(error).__name__, error)
    saved.write_text(json.dumps({"inputs": digest, "row": row}, indent=2))
    return row


def write_csv(path, rows):
    temporary = path.with_suffix(".tmp")
    with open(temporary, "w", newline="") as stream:
        writer = csv.DictWriter(stream, COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temporary, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", metavar="PATH", help="design or suite directory")
    parser.add_argument("--device", required=True,
                        help="ISE part name, device-package-speed, such as xc6slx45-csg324-3")
    parser.add_argument("--out", required=True, type=Path, help="result directory")
    parser.add_argument("--settings", default=os.environ.get("ISE_SETTINGS"),
                        help="settings64.sh of ISE (default: $ISE_SETTINGS, else PATH as it is)")
    parser.add_argument("--yosys", default=os.environ.get("YOSYS") or shutil.which("yosys"),
                        help="yosys that writes the BLIF (default: $YOSYS, else the one on PATH)")
    parser.add_argument("--stage", choices=["synthesis", "implementation", "bitstream"],
                        default="implementation", help="last stage (default: implementation)")
    parser.add_argument("--io-buffers", choices=["auto", "yes", "no"], default="auto",
                        help="auto: leave them out only when the ports do not fit the package")
    parser.add_argument("--set", action="append", default=[], metavar="NAME=VALUE",
                        help="a design constraint variable, such as clk_period_ns=5")
    parser.add_argument("--jobs", type=int, default=1, help="designs at once (default: 1)")
    parser.add_argument("--timeout", type=float, default=3600, help="seconds for each design")
    parser.add_argument("--resume", action="store_true",
                        help="keep the results of designs whose inputs did not change")
    options = parser.parse_args()
    for signum in (signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, stop_tools)
    if not re.match(r"^x[a-z0-9]+-[a-z0-9]+-\d[a-z0-9]*$|^x[a-z0-9]+-\d[a-z0-9]*-[a-z0-9]+$",
                    options.device):
        parser.error("--device needs device, package and speed, such as xc6slx45-csg324-3")
    if any("=" not in item for item in options.set):
        parser.error("--set needs NAME=VALUE")
    options.set = dict(item.split("=", 1) for item in options.set)
    options.out = options.out.resolve()
    designs = find_designs(options.paths)
    if any(d == options.out or d in options.out.parents for d in designs):
        parser.error("--out must not be inside a design directory")
    env = ise_environment(options.settings)
    if not options.yosys or not shutil.which(options.yosys):
        parser.error("yosys is needed for the BLIF netlists: give --yosys or set $YOSYS")
    options.yosys = os.path.abspath(shutil.which(options.yosys))
    options.out.mkdir(parents=True, exist_ok=True)

    rows = [None] * len(designs)
    with concurrent.futures.ThreadPoolExecutor(max(1, options.jobs)) as pool:
        futures = {pool.submit(run_design, d, options, env): i for i, d in enumerate(designs)}
        for done, future in enumerate(concurrent.futures.as_completed(futures), 1):
            row = rows[futures[future]] = future.result()
            write_csv(options.out / "results.csv", [r for r in rows if r])
            print("[%d/%d] %s/%s: %s %s" % (done, len(designs), row["suite"], row["name"],
                                            row["status"], row.get("reason", "")), flush=True)
    print("wrote", options.out / "results.csv")
    return 1 if any(r["status"] in ("failed", "timeout") for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
