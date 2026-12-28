<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# eth_phy_10g: context

## What it is

10G/25G BASE-R PCS/PMA PHY with a 64-bit XGMII interface and 64b/66b coding. A module of verilog-ethernet by Alex Forencich, copied unchanged at revision `77320a9471d19c7dd383914bc049e02d9f4f1ffb`, with every file it instantiates: `rtl/eth_phy_10g.v`, `rtl/eth_phy_10g_rx.v`, `rtl/eth_phy_10g_rx_ber_mon.v`, `rtl/eth_phy_10g_rx_frame_sync.v`, `rtl/eth_phy_10g_rx_if.v`, `rtl/eth_phy_10g_rx_watchdog.v`, `rtl/eth_phy_10g_tx.v`, `rtl/eth_phy_10g_tx_if.v`, `rtl/lfsr.v`, `rtl/xgmii_baser_dec_64.v`, `rtl/xgmii_baser_enc_64.v`. It is built with the default parameters of `eth_phy_10g`. License: `MIT`.

## Interface

Clocks: `rx_clk`, `tx_clk`.
Reset: `rx_rst`, `tx_rst`.
Inputs: `xgmii_txd`, `xgmii_txc`, `serdes_rx_data`, `serdes_rx_hdr`, `cfg_tx_prbs31_enable`, `cfg_rx_prbs31_enable`.
Outputs: `xgmii_rxd`, `xgmii_rxc`, `serdes_tx_data`, `serdes_tx_hdr`, `serdes_rx_bitslip`, `serdes_rx_reset_req`, `tx_bad_block`, `rx_error_count`, `rx_bad_block`, `rx_sequence_error` and 3 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s eth_phy_10g rtl/eth_phy_10g.v rtl/eth_phy_10g_rx.v rtl/eth_phy_10g_rx_ber_mon.v rtl/eth_phy_10g_rx_frame_sync.v rtl/eth_phy_10g_rx_if.v rtl/eth_phy_10g_rx_watchdog.v rtl/eth_phy_10g_tx.v rtl/eth_phy_10g_tx_if.v rtl/lfsr.v rtl/xgmii_baser_dec_64.v rtl/xgmii_baser_enc_64.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/eth_phy_10g/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Yosys 0.62 did not finish elaborating this design within 5 minutes when this directory was made: lfsr.v computes its masks with constant functions that are slow to evaluate. Icarus Verilog and Verilator read it at once.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- Upstream has vendor constraint scripts for the clock-domain crossings (`syn/vivado/*.tcl`, `syn/quartus*/*.sdc`); they name vendor cells and are not copied.
- `constraints/eth_phy_10g.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the author.
