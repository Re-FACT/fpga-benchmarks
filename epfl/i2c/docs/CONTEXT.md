<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# i2c: context

## What it is

EPFL combinational benchmark i2c: I2C controller, 147 inputs, 142 outputs. One of the random/control circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `random_control/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/i2c.blif`: the BLIF netlist (model `i2c`), 1357 logic nodes.
- `rtl/i2c.v`: the same circuit as gate-level Verilog (module `i2c`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 365 LUT-6 and 4 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `pi000`, `pi001`, `pi002`, `pi003`, `pi004`, `pi005`, `pi006`, `pi007`, `pi008`, `pi009`, `pi010`, `pi011` and 135 more.
Outputs: `po000`, `po001`, `po002`, `po003`, `po004`, `po005`, `po006`, `po007`, `po008`, `po009`, `po010`, `po011` and 130 more.
Each bit is a port of its own (in Verilog an escaped name such as `\pi000`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s i2c rtl/i2c.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- `constraints/i2c.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
