<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# mem_ctrl: context

## What it is

WISHBONE memory controller for SDRAM, SSRAM, flash and asynchronous memories (OpenCores mem_ctrl). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/mem_ctrl` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 14 Verilog files; the top is `mc_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clocks: `clk_i`, `mc_clk_i`.
Reset: `rst_i`.
Inputs: `wb_data_i`, `wb_addr_i`, `wb_sel_i`, `wb_we_i`, `wb_cyc_i`, `wb_stb_i`, `susp_req_i`, `resume_req_i`, `mc_br_pad_i`, `mc_ack_pad_i` and 3 more.
Outputs: `wb_data_o`, `wb_ack_o`, `wb_err_o`, `suspended_o`, `poc_o`, `mc_bg_pad_o`, `mc_addr_pad_o`, `mc_data_pad_o`, `mc_dp_pad_o`, `mc_doe_pad_doe_o` and 13 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s mc_top -I rtl rtl/mc_adr_sel.v rtl/mc_cs_rf.v rtl/mc_dp.v rtl/mc_incn_r.v rtl/mc_mem_if.v rtl/mc_obct.v rtl/mc_obct_top.v rtl/mc_rd_fifo.v rtl/mc_refresh.v rtl/mc_rf.v rtl/mc_timing.v rtl/mc_top.v rtl/mc_wb_if.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/mc_defines.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- mc_top.v uses nets that it does not declare (for example mc_sts_ir and cs_le_d); Verilog declares them implicitly and Yosys warns.
- `constraints/mem_ctrl.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the authors.
