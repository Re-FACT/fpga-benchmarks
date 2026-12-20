<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# des_perf_opt: context

## What it is

DES core, performance-optimized version with a 16-stage pipeline that takes one block per cycle (OpenCores des). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/des/perf_opt` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 13 Verilog files; the top is `des`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Inputs: `desIn`, `key`, `decrypt`.
Outputs: `desOut`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s des -I rtl rtl/crp.v rtl/des.v rtl/des3.v rtl/key_sel.v rtl/key_sel3.v rtl/sbox1.v rtl/sbox2.v rtl/sbox3.v rtl/sbox4.v rtl/sbox5.v rtl/sbox6.v rtl/sbox7.v rtl/sbox8.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- rtl/ also has the triple-DES top des3 and key_sel3, which the top des does not use.
- `constraints/des_perf_opt.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
