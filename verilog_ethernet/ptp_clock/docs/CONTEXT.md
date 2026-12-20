<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# ptp_clock: context

## What it is

IEEE 1588 PTP hardware clock with drift correction. A module of verilog-ethernet by Alex Forencich, copied unchanged at revision `77320a9471d19c7dd383914bc049e02d9f4f1ffb`, with every file it instantiates: `rtl/ptp_clock.v`. It is built with the default parameters of `ptp_clock`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `input_ts_96`, `input_ts_96_valid`, `input_ts_64`, `input_ts_64_valid`, `input_period_ns`, `input_period_fns`, `input_period_valid`, `input_adj_ns`, `input_adj_fns`, `input_adj_count` and 5 more.
Outputs: `input_adj_active`, `output_ts_96`, `output_ts_64`, `output_ts_step`, `output_pps`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s ptp_clock rtl/ptp_clock.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/ptp_clock/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- Upstream has vendor constraint scripts for the clock-domain crossings (`syn/vivado/*.tcl`, `syn/quartus*/*.sdc`); they name vendor cells and are not copied.
- `constraints/ptp_clock.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the author.
