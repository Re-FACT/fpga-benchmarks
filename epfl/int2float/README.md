<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# int2float

EPFL combinational benchmark int2float: integer to float converter, 11 inputs, 7 outputs.

A circuit of the EPFL Combinational Benchmark Suite, copied from https://github.com/lsils/benchmarks (`random_control/int2float.v` and `random_control/int2float.blif`, revision `82d8cc6910419298e713a46644ed59fd3df53038`). The directory has the circuit as Verilog (`rtl/`) and as BLIF (`netlist/`). License: `MIT`, and `LICENSE` is the upstream one. The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `top`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
