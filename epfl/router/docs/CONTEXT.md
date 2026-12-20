<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# router: context

## What it is

EPFL combinational benchmark router: lookahead XY router, 60 inputs, 30 outputs. One of the random/control circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `random_control/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/router.blif`: the BLIF netlist (model `top`), 284 logic nodes.
- `rtl/router.v`: the same circuit as gate-level Verilog (module `top`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 89 LUT-6 and 7 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `dest_x[29:0]`, `dest_y[29:0]`.
Outputs: `outport[29:0]`.
Each bit is a port of its own (in Verilog an escaped name such as `\dest_x[0]`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s top rtl/router.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- `constraints/router.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
