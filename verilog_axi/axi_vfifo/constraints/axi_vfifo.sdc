# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of axi_vfifo: the clocks clk, s_axis_clk, m_axis_clk, m_axi_clk.
create_clock -period $clk_period_ns clk
create_clock -period $clk_period_ns s_axis_clk
create_clock -period $clk_period_ns m_axis_clk
create_clock -period $clk_period_ns m_axi_clk
# The clock groups are asynchronous to each other: the design crosses between them with synchronizers and asynchronous FIFOs.
set_clock_groups -asynchronous -group {clk} -group {s_axis_clk} -group {m_axis_clk} -group {m_axi_clk}
