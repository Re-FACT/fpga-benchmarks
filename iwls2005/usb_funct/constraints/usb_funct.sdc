# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The fpga-benchmarks Authors
#
# Timing constraints of usb_funct: the clocks clk_i, phy_clk_pad_i.
create_clock -period $clk_period_ns clk_i
create_clock -period $clk_period_ns phy_clk_pad_i
