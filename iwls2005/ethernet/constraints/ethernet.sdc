# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of ethernet: the clocks wb_clk_i, mtx_clk_pad_i, mrx_clk_pad_i.
create_clock -period $clk_period_ns wb_clk_i
create_clock -period $clk_period_ns mtx_clk_pad_i
create_clock -period $clk_period_ns mrx_clk_pad_i
