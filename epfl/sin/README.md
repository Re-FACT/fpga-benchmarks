<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# sin

EPFL combinational benchmark sin: sine, 24 inputs, 25 outputs.

A circuit of the EPFL Combinational Benchmark Suite, copied from https://github.com/lsils/benchmarks (`arithmetic/sin.v` and `arithmetic/sin.blif`, revision `82d8cc6910419298e713a46644ed59fd3df53038`). The directory has the circuit as Verilog (`rtl/`) and as BLIF (`netlist/`). License: `MIT`, and `LICENSE` is the upstream one. The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `top`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
