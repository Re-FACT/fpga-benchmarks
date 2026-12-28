# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of eth_mac_phy_10g_fifo: the clocks rx_clk, tx_clk, logic_clk, ptp_sample_clk.
create_clock -period $clk_period_ns rx_clk
create_clock -period $clk_period_ns tx_clk
create_clock -period $clk_period_ns logic_clk
create_clock -period $clk_period_ns ptp_sample_clk
# The clock groups are asynchronous to each other: the design crosses between them with synchronizers and asynchronous FIFOs.
set_clock_groups -asynchronous -group {rx_clk} -group {tx_clk} -group {logic_clk} -group {ptp_sample_clk}
