<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# simple_spi: context

## What it is

Simple SPI master with WISHBONE interface and 4-entry FIFOs (OpenCores simple_spi). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/simple_spi` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 3 Verilog files; the top is `simple_spi_top`. License: `LicenseRef-opencores-unrestricted`.

`rtl/timescale.v` was added for fpga-benchmarks; see the notes below.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `cyc_i`, `stb_i`, `adr_i`, `we_i`, `dat_i`, `miso_i`.
Outputs: `dat_o`, `ack_o`, `inta_o`, `sck_o`, `mosi_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s simple_spi_top -I rtl rtl/fifo4.v rtl/simple_spi_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- Both files `include timescale.v (between synopsys translate_off and translate_on), which the IWLS 2005 set does not have for this core; rtl/timescale.v was added here as a copy of the one of the i2c core by the same author (`timescale 1ns / 10ps).
- `constraints/simple_spi.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
