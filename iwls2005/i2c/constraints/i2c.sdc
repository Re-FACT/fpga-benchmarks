# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of i2c: the clock wb_clk_i.
create_clock -period $clk_period_ns wb_clk_i
