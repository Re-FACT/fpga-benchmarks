<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# vga_lcd: context

## What it is

Enhanced VGA/LCD controller with WISHBONE master and slave interfaces (OpenCores vga_lcd). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/vga_lcd` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 17 Verilog files; the top is `vga_enh_top`. License: `LicenseRef-opencores-unrestricted AND LGPL-2.1-or-later`.

## Interface

Clocks: `wb_clk_i`, `clk_p_i`.
Reset: `wb_rst_i`, `rst_i`.
Inputs: `wbs_adr_i`, `wbs_dat_i`, `wbs_sel_i`, `wbs_we_i`, `wbs_stb_i`, `wbs_cyc_i`, `wbm_dat_i`, `wbm_ack_i`, `wbm_err_i`.
Outputs: `wb_inta_o`, `wbs_dat_o`, `wbs_ack_o`, `wbs_rty_o`, `wbs_err_o`, `wbm_adr_o`, `wbm_cti_o`, `wbm_bte_o`, `wbm_sel_o`, `wbm_we_o` and 10 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s vga_enh_top -I rtl rtl/generic_dpram.v rtl/generic_spram.v rtl/vga_clkgen.v rtl/vga_colproc.v rtl/vga_csm_pb.v rtl/vga_cur_cregs.v rtl/vga_curproc.v rtl/vga_enh_top.v rtl/vga_fifo.v rtl/vga_fifo_dc.v rtl/vga_pgen.v rtl/vga_tgen.v rtl/vga_vtim.v rtl/vga_wb_master.v rtl/vga_wb_slave.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v`, `rtl/vga_defines.v` are read with `` `include`` by the other files, so they are listed as `rtl_other` and not compiled on their own.
- The hardware cursor modules vga_curproc and vga_cur_cregs are used only when VGA_HWC0 or VGA_HWC1 is defined; vga_defines.v leaves both off.
- `constraints/vga_lcd.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the authors.
