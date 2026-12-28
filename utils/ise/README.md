<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->

# Run the benchmarks in Xilinx ISE

`run_ise.py` runs design directories through ISE (XST, ngdbuild, map, par, trce) on a device that
you name, and writes `results.csv`. It needs ISE 14.7 with a licence for the device, and Python
3.8 or later, and Yosys for the BLIF netlists (`--yosys`, `$YOSYS` or `yosys` on `PATH`).

From the root of the repository:

```sh
export XILINXD_LICENSE_FILE=/path/to/ise.lic
utils/ise/run_ise.py --settings /path/to/ISE_DS/settings64.sh \
    --device xc7a200t-fbg676-2 --out utils/ise/results/xc7a200t \
    --yosys /path/to/yosys --jobs 4 processors crypto vtr_benchmarks koios_benchmarks
```

A path is one design (`crypto/aes`) or a directory of designs (`crypto`). `--device` has no
default. It takes the ISE part name: device, package and speed.

| Option | Meaning |
|---|---|
| `--stage` | `synthesis`, `implementation` (default) or `bitstream` |
| `--yosys PATH` | the Yosys that writes the BLIF netlists |
| `--jobs N` | designs at once; large designs need several GB each |
| `--timeout S` | seconds for each design (default 3600) |
| `--resume` | keep the rows of designs whose files and options did not change |
| `--set NAME=VALUE` | a design constraint variable, such as `clk_period_ns=5` |
| `--io-buffers` | `auto` (default), `yes` or `no` |

## Results

`results.csv` has one row for each design, written again after each one. The copy of the design,
the ISE project files and the reports are in `designs/<suite>__<design>/` of the result directory.

- `status` is `passed`, `failed`, `skipped` or `timeout`. `stage` is the last stage that started,
  and `reason` is the first error of the tool.
- A value that does not exist is empty, not 0.
- `bram_large` and `bram_small` are RAMB16 and RAMB8 on Spartan-6, RAMB36 and RAMB18 on 7 series.
- `fmax_mhz` is that of the slowest constrained clock. `clocks` has each of them.
- A design can pass and miss its clock period: `setup_wns_ns` is then negative.
- With `--stage synthesis` the run stops after XST and writes the netlists. LUTs, FFs, DSPs and
  Fmax are the estimates of XST; block RAMs are counted in the netlist; `slices` is empty. Use
  another `--out` than for a full run, which this would overwrite.

## Netlists

Each design that gets through synthesis has its post-synthesis netlist in three forms, also when
it then fails to fit the device:

- `design.ngc`: the netlist of XST.
- `design_synth.v`: Verilog, written by `netgen`.
- `design.blif`: written by Yosys from `design_synth.v`. It keeps the Xilinx primitives as
  `.gate` lines, with their parameters (such as the truth table of a LUT) in `.param` lines,
  which is an extension of Yosys to BLIF. A primitive that Yosys does not know is a black box.

The column `netlist` is `yes`, or why a netlist could not be written. This does not change the
`status` of the design.

## What differs from other flows

- **I/O buffers.** A design with more ports than the package has pins is run without them
  (`io_buffers` is `no`). Its `io` counts the ports, and its timing has no pad delays. Compare
  such rows only with other rows without I/O buffers.
- **SystemVerilog.** XST does not read it, so these designs are `skipped`.
- **VTR memories.** `single_port_ram` and `dual_port_ram` come from `vtr_memories.v`.
- **Constraints.** Only `create_clock` of the SDC files is translated, to a `PERIOD` constraint.
  Any other command fails the design.
