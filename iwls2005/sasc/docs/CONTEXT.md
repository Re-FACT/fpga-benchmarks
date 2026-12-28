<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# sasc: context

## What it is

Simple asynchronous serial controller (UART) with 4-entry FIFOs (OpenCores sasc). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/sasc` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 4 Verilog files; the top is `sasc_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `rxd_i`, `cts_i`, `sio_ce`, `sio_ce_x4`, `din_i`, `re_i`, `we_i`.
Outputs: `txd_o`, `rts_o`, `dout_o`, `full_o`, `empty_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sasc_top -I rtl rtl/sasc_brg.v rtl/sasc_fifo4.v rtl/sasc_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- sasc_top takes its baud-rate enables as inputs; sasc_brg.v, the baud-rate generator, is in rtl/ but not instantiated.
- `constraints/sasc.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
