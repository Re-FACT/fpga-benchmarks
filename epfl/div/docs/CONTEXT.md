<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# div: context

## What it is

EPFL combinational benchmark div: divisor, 128 inputs, 128 outputs. One of the arithmetic circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `arithmetic/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/div.blif`: the BLIF netlist (model `top`), 57247 logic nodes.
- `rtl/div.v`: the same circuit as gate-level Verilog (module `top`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 9311 LUT-6 and 867 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `a[63:0]`, `b[63:0]`.
Outputs: `quotient[63:0]`, `remainder[63:0]`.
Each bit is a port of its own (in Verilog an escaped name such as `\a[0]`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s top rtl/div.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- `constraints/div.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
