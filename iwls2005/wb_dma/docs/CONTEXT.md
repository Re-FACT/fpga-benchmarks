<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# wb_dma: context

## What it is

WISHBONE DMA controller (OpenCores wb_dma). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/wb_dma` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 13 Verilog files; the top is `wb_dma_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `wb0s_data_i`, `wb0_addr_i`, `wb0_sel_i`, `wb0_we_i`, `wb0_cyc_i`, `wb0_stb_i`, `wb0m_data_i`, `wb0_ack_i`, `wb0_err_i`, `wb0_rty_i` and 13 more.
Outputs: `wb0s_data_o`, `wb0_ack_o`, `wb0_err_o`, `wb0_rty_o`, `wb0m_data_o`, `wb0_addr_o`, `wb0_sel_o`, `wb0_we_o`, `wb0_cyc_o`, `wb0_stb_o` and 13 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s wb_dma_top -I rtl rtl/wb_dma_ch_arb.v rtl/wb_dma_ch_pri_enc.v rtl/wb_dma_ch_rf.v rtl/wb_dma_ch_sel.v rtl/wb_dma_de.v rtl/wb_dma_inc30r.v rtl/wb_dma_pri_enc_sub.v rtl/wb_dma_rf.v rtl/wb_dma_top.v rtl/wb_dma_wb_if.v rtl/wb_dma_wb_mast.v rtl/wb_dma_wb_slv.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/wb_dma_defines.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- `constraints/wb_dma.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
