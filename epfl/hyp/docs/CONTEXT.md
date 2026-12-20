<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# hyp: context

## What it is

EPFL combinational benchmark hyp: hypotenuse, 256 inputs, 128 outputs. One of the arithmetic circuits of the EPFL Combinational Benchmark Suite (IWLS 2015), copied unchanged from `arithmetic/` of https://github.com/lsils/benchmarks at revision `82d8cc6910419298e713a46644ed59fd3df53038`. The circuits are intentionally unoptimized gate-level descriptions, made to test logic optimization and mapping. License: `MIT`.

- `netlist/hyp.blif`: the BLIF netlist (model `top`), 214335 logic nodes.

The upstream README gives, for the original circuit mapped with ABC `if -K 6`, 44635 LUT-6 and 4194 levels. Upstream also has the circuit as VHDL and AIGER, and the best known LUT-6 mappings under `best_results/`; they are not copied here.

## Interface

No clock: the circuit is combinational.
Inputs: `a[127:0]`, `b[127:0]`.
Outputs: `hypotenuse[127:0]`.
Each bit is a port of its own (in Verilog an escaped name such as `\a[0]`), so the manifest has no `ports` list.

## How to verify

Yosys or ABC read the BLIF netlist, for example `yosys -p 'read_blif netlist/hyp.blif'`.

There is no testbench in this directory. A check that the Verilog and the BLIF netlist agree is an equivalence check (for example ABC `cec`), which was not run when this directory was made.

## Notes for changes

- Do not edit the copied files: their source is the EPFL benchmark repository.
- Upstream has hyp.v (10.3 MB), over the 5 MiB limit of an rtl file; this directory has only the BLIF netlist, so it is a netlist-only design.
- `constraints/hyp.sdc` times the paths from inputs to outputs with a virtual clock of `$clk_period_ns`, default 10 ns, an assumption.
