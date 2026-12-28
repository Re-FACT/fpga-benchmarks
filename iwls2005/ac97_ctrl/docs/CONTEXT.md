<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# ac97_ctrl: context

## What it is

WISHBONE AC'97 audio codec controller with DMA request outputs (OpenCores ac97_ctrl). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/ac97_ctrl` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 16 Verilog files; the top is `ac97_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clocks: `clk_i`, `bit_clk_pad_i`.
Reset: `rst_i`.
Inputs: `wb_data_i`, `wb_addr_i`, `wb_sel_i`, `wb_we_i`, `wb_cyc_i`, `wb_stb_i`, `dma_ack_i`, `sdata_pad_i`.
Outputs: `wb_data_o`, `wb_ack_o`, `wb_err_o`, `int_o`, `dma_req_o`, `suspended_o`, `sync_pad_o`, `sdata_pad_o`, `ac97_reset_pad_o_`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s ac97_top -I rtl rtl/ac97_cra.v rtl/ac97_dma_if.v rtl/ac97_dma_req.v rtl/ac97_fifo_ctrl.v rtl/ac97_in_fifo.v rtl/ac97_int.v rtl/ac97_out_fifo.v rtl/ac97_prc.v rtl/ac97_rf.v rtl/ac97_rst.v rtl/ac97_sin.v rtl/ac97_soc.v rtl/ac97_sout.v rtl/ac97_top.v rtl/ac97_wb_if.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/ac97_defines.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- OpenFPGA leaves this design out of its IWLS 2005 task, with the note that it requires falling-edge latches.
- `constraints/ac97_ctrl.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the authors.
