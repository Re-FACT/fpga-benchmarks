# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of vga_lcd: the clocks wb_clk_i, clk_p_i.
create_clock -period $clk_period_ns wb_clk_i
create_clock -period $clk_period_ns clk_p_i
