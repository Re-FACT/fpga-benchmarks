<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# ss_pcm: context

## What it is

Single-slot PCM serial interface, slave side (OpenCores ss_pcm). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/ss_pcm` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 2 Verilog files; the top is `pcm_slv_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `ssel`, `pcm_clk_i`, `pcm_sync_i`, `pcm_din_i`, `din_i`, `re_i`, `we_i`.
Outputs: `pcm_dout_o`, `dout_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s pcm_slv_top -I rtl rtl/pcm_slv_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- `constraints/ss_pcm.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
