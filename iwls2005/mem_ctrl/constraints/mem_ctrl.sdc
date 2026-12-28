# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of mem_ctrl: the clocks clk_i, mc_clk_i.
create_clock -period $clk_period_ns clk_i
create_clock -period $clk_period_ns mc_clk_i
