<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# ethernet: context

## What it is

10/100 Ethernet MAC with WISHBONE master and slave interfaces and MII management (OpenCores ethmac). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/ethernet` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 26 Verilog files; the top is `eth_top`. License: `LGPL-2.1-or-later`.

## Interface

Clocks: `wb_clk_i`, `mtx_clk_pad_i`, `mrx_clk_pad_i`.
Reset: `wb_rst_i`.
Inputs: `wb_dat_i`, `wb_adr_i`, `wb_sel_i`, `wb_we_i`, `wb_cyc_i`, `wb_stb_i`, `m_wb_dat_i`, `m_wb_ack_i`, `m_wb_err_i`, `mrxd_pad_i` and 5 more.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_err_o`, `m_wb_adr_o`, `m_wb_sel_o`, `m_wb_we_o`, `m_wb_dat_o`, `m_wb_cyc_o`, `m_wb_stb_o`, `mtxd_pad_o` and 6 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s eth_top -I rtl rtl/eth_clockgen.v rtl/eth_crc.v rtl/eth_fifo.v rtl/eth_maccontrol.v rtl/eth_macstatus.v rtl/eth_miim.v rtl/eth_outputcontrol.v rtl/eth_random.v rtl/eth_receivecontrol.v rtl/eth_register.v rtl/eth_registers.v rtl/eth_rxaddrcheck.v rtl/eth_rxcounters.v rtl/eth_rxethmac.v rtl/eth_rxstatem.v rtl/eth_shiftreg.v rtl/eth_spram_256x32.v rtl/eth_top.v rtl/eth_transmitcontrol.v rtl/eth_txcounters.v rtl/eth_txethmac.v rtl/eth_txstatem.v rtl/eth_wishbone.v rtl/xilinx_dist_ram_16x32.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/eth_defines.v`, `rtl/timescale.v` are read with `` `include`` by the other files, so they are listed as `rtl_other` and not compiled on their own.
- xilinx_dist_ram_16x32.v instantiates the Xilinx primitive RAM16X1D; eth_fifo.v uses it only when ETH_FIFO_XILINX is defined, which eth_defines.v leaves off.
- tb/eth_cop.v is the WISHBONE traffic cop of the upstream testbench, not a testbench top; it is listed as extra_files.
- `constraints/ethernet.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the authors.
