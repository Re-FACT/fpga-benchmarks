<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# i2c: context

## What it is

I2C master controller with WISHBONE interface (OpenCores i2c). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/i2c` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 5 Verilog files; the top is `i2c_master_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`, `arst_i`.
Inputs: `wb_adr_i`, `wb_dat_i`, `wb_we_i`, `wb_stb_i`, `wb_cyc_i`, `scl_pad_i`, `sda_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_inta_o`, `scl_pad_o`, `scl_padoen_o`, `sda_pad_o`, `sda_padoen_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s i2c_master_top -I rtl rtl/i2c_master_bit_ctrl.v rtl/i2c_master_byte_ctrl.v rtl/i2c_master_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/i2c_master_defines.v`, `rtl/timescale.v` are read with `` `include`` by the other files, so they are listed as `rtl_other` and not compiled on their own.
- `constraints/i2c.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
