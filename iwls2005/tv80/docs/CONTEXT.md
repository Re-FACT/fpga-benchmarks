<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# tv80: context

## What it is

TV80, an 8-bit Z80-compatible microprocessor core, with its synchronous top tv80s. One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/tv80` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 5 Verilog files; the top is `tv80s`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `reset_n`.
Inputs: `wait_n`, `int_n`, `nmi_n`, `busrq_n`, `di`.
Outputs: `m1_n`, `mreq_n`, `iorq_n`, `rd_n`, `wr_n`, `rfsh_n`, `halt_n`, `busak_n`, `A`, `do`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s tv80s -I rtl rtl/tv80_alu.v rtl/tv80_core.v rtl/tv80_mcode.v rtl/tv80_reg.v rtl/tv80s.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `constraints/tv80.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
