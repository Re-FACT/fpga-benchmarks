<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# wb_conmax: context

## What it is

WISHBONE interconnect matrix with 8 masters and 16 slaves (OpenCores wb_conmax). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/wb_conmax` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 9 Verilog files; the top is `wb_conmax_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `m0_data_i`, `m0_addr_i`, `m0_sel_i`, `m0_we_i`, `m0_cyc_i`, `m0_stb_i`, `m1_data_i`, `m1_addr_i`, `m1_sel_i`, `m1_we_i` and 102 more.
Outputs: `m0_data_o`, `m0_ack_o`, `m0_err_o`, `m0_rty_o`, `m1_data_o`, `m1_ack_o`, `m1_err_o`, `m1_rty_o`, `m2_data_o`, `m2_ack_o` and 118 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s wb_conmax_top -I rtl rtl/wb_conmax_arb.v rtl/wb_conmax_master_if.v rtl/wb_conmax_msel.v rtl/wb_conmax_pri_dec.v rtl/wb_conmax_pri_enc.v rtl/wb_conmax_rf.v rtl/wb_conmax_slave_if.v rtl/wb_conmax_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/wb_conmax_defines.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- `constraints/wb_conmax.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
