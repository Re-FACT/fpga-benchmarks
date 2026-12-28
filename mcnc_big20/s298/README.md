<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# s298

MCNC benchmark circuit s298 (ISCAS-89 sequential circuit s298): sequential, 4 inputs, 6 outputs, 14 flip-flops.

An MCNC benchmark circuit, copied from https://github.com/lnis-uofu/OpenFPGA (`openfpga_flow/benchmarks/mcnc_big20/s298`, revision `b939993e873582fef845a0f5a288f70f4ede63c1`). The directory has the circuit as Verilog (`rtl/`), as BLIF (`netlist/`) and its switching activity (`activity/`), as OpenFPGA uses them. License: `LicenseRef-mcnc-benchmark` (no notice in the files; see `LICENSE`). The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `s298`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
