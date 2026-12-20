<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# mem_ctrl: context

## What it is

EPFL combinational benchmark mem_ctrl: memory controller, 1204 inputs, 1231 outputs. One of the random/control circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `random_control/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/mem_ctrl.blif`: the BLIF netlist (model `mem_ctrl`), 47110 logic nodes.
- `rtl/mem_ctrl.v`: the same circuit as gate-level Verilog (module `mem_ctrl`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 12096 LUT-6 and 25 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `pi0000`, `pi0001`, `pi0002`, `pi0003`, `pi0004`, `pi0005`, `pi0006`, `pi0007`, `pi0008`, `pi0009`, `pi0010`, `pi0011` and 1192 more.
Outputs: `po0000`, `po0001`, `po0002`, `po0003`, `po0004`, `po0005`, `po0006`, `po0007`, `po0008`, `po0009`, `po0010`, `po0011` and 1219 more.
Each bit is a port of its own (in Verilog an escaped name such as `\pi0000`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s mem_ctrl rtl/mem_ctrl.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- `constraints/mem_ctrl.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
