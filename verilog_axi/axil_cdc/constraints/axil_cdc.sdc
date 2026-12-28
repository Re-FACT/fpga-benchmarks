# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of axil_cdc: the clocks s_clk, m_clk.
create_clock -period $clk_period_ns s_clk
create_clock -period $clk_period_ns m_clk
# The clock groups are asynchronous to each other: the design crosses between them with synchronizers and asynchronous FIFOs.
set_clock_groups -asynchronous -group {s_clk} -group {m_clk}
