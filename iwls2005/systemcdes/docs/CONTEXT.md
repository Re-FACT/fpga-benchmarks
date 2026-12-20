<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# systemcdes: context

## What it is

DES core, translated to Verilog from a SystemC model (OpenCores systemcdes). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/systemcdes` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 11 Verilog files; the top is `des`. License: `LGPL-2.1-or-later`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `load_i`, `decrypt_i`, `data_i`, `key_i`.
Outputs: `data_o`, `ready_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s des -I rtl rtl/des.v rtl/desround.v rtl/key_gen.v rtl/s1.v rtl/s2.v rtl/s3.v rtl/s4.v rtl/s5.v rtl/s6.v rtl/s7.v rtl/s8.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `constraints/systemcdes.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
