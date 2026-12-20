# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of eth_mac_1g_rgmii_fifo: the clocks gtx_clk, gtx_clk90, logic_clk, rgmii_rx_clk.
create_clock -period $clk_period_ns gtx_clk
# gtx_clk90 is gtx_clk shifted by 90 degrees: its edges are $clk90_rise_ns and $clk90_fall_ns, a quarter and three quarters of the period.
create_clock -period $clk_period_ns -waveform {$clk90_rise_ns $clk90_fall_ns} gtx_clk90
create_clock -period $clk_period_ns logic_clk
create_clock -period $clk_period_ns rgmii_rx_clk
# The clock groups are asynchronous to each other: the design crosses between them with synchronizers and asynchronous FIFOs.
set_clock_groups -asynchronous -group {gtx_clk gtx_clk90} -group {logic_clk} -group {rgmii_rx_clk}
