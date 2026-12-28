<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# fpu: context

## What it is

Single-precision IEEE 754 floating-point unit: add, subtract, multiply, divide (OpenCores fpu). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/fpu` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 6 Verilog files; the top is `fpu`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Inputs: `rmode`, `fpu_op`, `opa`, `opb`.
Outputs: `out`, `inf`, `snan`, `qnan`, `ine`, `overflow`, `underflow`, `zero`, `div_by_zero`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made:

```
iverilog -g2005 -t null -s fpu -I rtl rtl/except.v rtl/fpu.v rtl/post_norm.v rtl/pre_norm.v rtl/pre_norm_fmul.v rtl/primitives.v
```

The first messages were:

```
rtl/post_norm.v:566: error: Unable to bind wire/reg/memory `test.u0.fracta' in `fpu.u4'
rtl/post_norm.v:566: error: Failed to elaborate input port 'in' expression (test.u0.fracta) in instance u4.ud000 of module: delay2.
rtl/post_norm.v:567: error: Unable to bind wire/reg/memory `test.u0.fractb' in `fpu.u4'
rtl/post_norm.v:567: error: Failed to elaborate input port 'in' expression (test.u0.fractb) in instance u4.ud001 of module: delay2.
rtl/post_norm.v:579: error: Unable to bind wire/reg/memory `test.u0.fdiv_opa['sd49:'sd26]' in `fpu.u4'
rtl/post_norm.v:579: error: Failed to elaborate input port 'in' expression (test.u0.fdiv_opa['sd49:'sd26]) in instance u4.ud020 of module: delay3.
```

Yosys reads and elaborates it:

```
yosys -p 'read_verilog -I rtl rtl/except.v rtl/fpu.v rtl/post_norm.v rtl/pre_norm.v rtl/pre_norm_fmul.v rtl/primitives.v; hierarchy -check -top fpu'
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- post_norm.v has debug code between synopsys translate_off and translate_on that names the hierarchy of the upstream testbench (test.u0); tools that skip those regions, such as Yosys, read the design, and Icarus Verilog does not.
- OpenFPGA leaves this design out of its IWLS 2005 task: with Yosys 0.22, ABC did not finish on it, which OpenFPGA puts down to its many combinational loops.
- `constraints/fpu.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
