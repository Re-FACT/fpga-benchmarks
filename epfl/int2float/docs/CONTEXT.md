<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# int2float: context

## What it is

EPFL combinational benchmark int2float: integer to float converter, 11 inputs, 7 outputs. One of the random/control circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `random_control/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/int2float.blif`: the BLIF netlist (model `top`), 260 logic nodes.
- `rtl/int2float.v`: the same circuit as gate-level Verilog (module `top`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 49 LUT-6 and 3 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `B[10:0]`.
Outputs: `M[3:0]`, `E[2:0]`.
Each bit is a port of its own (in Verilog an escaped name such as `\B[0]`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s top rtl/int2float.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- `constraints/int2float.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
