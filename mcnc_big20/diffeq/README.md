<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# diffeq

MCNC benchmark circuit diffeq (differential equation solver): sequential, 28 inputs, 3 outputs, 305 flip-flops.

An MCNC benchmark circuit, copied from https://github.com/lnis-uofu/OpenFPGA (`openfpga_flow/benchmarks/mcnc_big20/diffeq`, revision `b939993e873582fef845a0f5a288f70f4ede63c1`). The directory has the circuit as Verilog (`rtl/`), as BLIF (`netlist/`) and its switching activity (`activity/`), as OpenFPGA uses them. License: `LicenseRef-mcnc-benchmark` (no notice in the files; see `LICENSE`). The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `diffeq`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
