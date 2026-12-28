#!/usr/bin/env python3
"""Build the design dashboard from the design.json files of the repository.

Usage: python3 dashboard/build.py [output directory, default _site]

The output is one self-contained index.html. It needs Python 3.8 or later and
nothing else.
"""
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "dashboard" / "template.html"
LANGUAGES = {".v": "verilog", ".sv": "systemverilog", ".vhd": "vhdl", ".vhdl": "vhdl"}
NAMES = {"verilog": "Verilog", "systemverilog": "SystemVerilog", "vhdl": "VHDL"}


def design_entry(manifest):
    """The fields of one design that the dashboard shows."""
    data = json.loads(manifest.read_text(encoding="utf-8"))
    directory = manifest.parent
    files = data["files"]
    languages, lines = set(), 0
    for entry in files:
        if entry["type"] not in ("rtl", "rtl_include"):
            continue
        path = directory / entry["path"]
        language = entry.get("language") or LANGUAGES.get(path.suffix.lower())
        if language in NAMES:
            languages.add(NAMES[language])
        if path.is_file():
            lines += path.read_bytes().count(b"\n")
    ports = data.get("ports", [])
    origin = data.get("origin", {})
    return {
        "suite": directory.parent.name,
        "name": data["name"],
        "path": directory.relative_to(ROOT).as_posix(),
        "description": data.get("description", ""),
        "license": data["license"],
        "top": data["top"],
        "languages": sorted(languages),
        "lines": lines,
        "files": sum(1 for f in files if f["type"] in ("rtl", "rtl_include", "netlist")),
        "clocks": sum(1 for p in ports if p["function"] == "clock" and p["direction"] == "in") if ports else None,
        "testbench": any(f["type"] == "testbench" for f in files),
        "tags": data.get("tags", []),
        "features": data.get("needs", {}).get("features", []),
        "issues": data.get("known_issues", []),
        "origin": origin.get("url", ""),
        "revision": origin.get("revision", ""),
    }


def main():
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    manifests = sorted(ROOT.glob("*/*/design.json"))
    if not manifests:
        sys.exit("No design.json found")
    repository = os.environ.get("GITHUB_REPOSITORY", "Re-FACT/fpga-benchmarks")
    data = {
        "repository": f"https://github.com/{repository}",
        "revision": os.environ.get("GITHUB_SHA", "main"),
        "designs": [design_entry(m) for m in manifests],
    }
    # "</" would end the script element that holds the data.
    text = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page.replace("/*DATA*/null", text), encoding="utf-8")
    print(f"{len(data['designs'])} designs written to {out / 'index.html'}")


if __name__ == "__main__":
    main()
