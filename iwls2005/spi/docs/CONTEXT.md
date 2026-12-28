<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# spi: context

## What it is

SPI master controller with WISHBONE interface (OpenCores spi). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/spi` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 5 Verilog files; the top is `spi_top`. License: `LGPL-2.1-or-later`.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`.
Inputs: `wb_adr_i`, `wb_dat_i`, `wb_sel_i`, `wb_we_i`, `wb_stb_i`, `wb_cyc_i`, `miso_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_err_o`, `wb_int_o`, `ss_pad_o`, `sclk_pad_o`, `mosi_pad_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s spi_top -I rtl rtl/spi_clgen.v rtl/spi_shift.v rtl/spi_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/spi_defines.v`, `rtl/timescale.v` are read with `` `include`` by the other files, so they are listed as `rtl_other` and not compiled on their own.
- `constraints/spi.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
