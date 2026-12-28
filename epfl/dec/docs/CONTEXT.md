<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# dec: context

## What it is

EPFL combinational benchmark dec: decoder, 8 inputs, 256 outputs. One of the random/control circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `random_control/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/dec.blif`: the BLIF netlist (model `top`), 304 logic nodes.
- `rtl/dec.v`: the same circuit as gate-level Verilog (module `dec`).

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 287 LUT-6 and 2 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `count[7:0]`.
Outputs: `selectp1[127:0]`, `selectp2[127:0]`.
Each bit is a port of its own (in Verilog an escaped name such as `\count[0]`), so the manifest has no `ports` list.

## How to verify

The Verilog compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s dec rtl/dec.v
```

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- The Verilog module is dec and the BLIF model is top: the two views name the circuit differently upstream.
- `constraints/dec.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
