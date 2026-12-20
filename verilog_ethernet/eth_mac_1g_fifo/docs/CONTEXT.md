<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# eth_mac_1g_fifo: context

## What it is

1G Ethernet MAC with GMII-style 8-bit interface and asynchronous TX and RX FIFOs of 4096 bytes. A module of verilog-ethernet by Alex Forencich, copied unchanged at revision `77320a9471d19c7dd383914bc049e02d9f4f1ffb`, with every file it instantiates: `lib/axis/rtl/axis_adapter.v`, `lib/axis/rtl/axis_async_fifo.v`, `lib/axis/rtl/axis_async_fifo_adapter.v`, `rtl/axis_gmii_rx.v`, `rtl/axis_gmii_tx.v`, `rtl/eth_mac_1g.v`, `rtl/eth_mac_1g_fifo.v`, `rtl/lfsr.v`, `rtl/mac_ctrl_rx.v`, `rtl/mac_ctrl_tx.v`, `rtl/mac_pause_ctrl_rx.v`, `rtl/mac_pause_ctrl_tx.v`. It is built with the default parameters of `eth_mac_1g_fifo`. License: `MIT`.

## Interface

Clocks: `rx_clk`, `tx_clk`, `logic_clk`.
Reset: `rx_rst`, `tx_rst`, `logic_rst`.
Inputs: `tx_axis_tdata`, `tx_axis_tkeep`, `tx_axis_tvalid`, `tx_axis_tlast`, `tx_axis_tuser`, `rx_axis_tready`, `gmii_rxd`, `gmii_rx_dv`, `gmii_rx_er`, `rx_clk_enable` and 6 more.
Outputs: `tx_axis_tready`, `rx_axis_tdata`, `rx_axis_tkeep`, `rx_axis_tvalid`, `rx_axis_tlast`, `rx_axis_tuser`, `gmii_txd`, `gmii_tx_en`, `gmii_tx_er`, `tx_error_underflow` and 8 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s eth_mac_1g_fifo rtl/axis_adapter.v rtl/axis_async_fifo.v rtl/axis_async_fifo_adapter.v rtl/axis_gmii_rx.v rtl/axis_gmii_tx.v rtl/eth_mac_1g.v rtl/eth_mac_1g_fifo.v rtl/lfsr.v rtl/mac_ctrl_rx.v rtl/mac_ctrl_tx.v rtl/mac_pause_ctrl_rx.v rtl/mac_pause_ctrl_tx.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/eth_mac_1g_fifo/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream and in `lib/axis/rtl/` (verilog-axis); here they are all in `rtl/`.
- Yosys 0.62 did not finish elaborating this design within 5 minutes when this directory was made: lfsr.v computes its masks with constant functions that are slow to evaluate. Icarus Verilog and Verilator read it at once.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- Upstream has vendor constraint scripts for the clock-domain crossings (`syn/vivado/*.tcl`, `syn/quartus*/*.sdc`); they name vendor cells and are not copied.
- `constraints/eth_mac_1g_fifo.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the author.
