<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axi_crossbar

AXI4 crossbar, 4 masters by 4 slaves, 32-bit data and address, with register slices.

Copied from https://github.com/alexforencich/verilog-axi (revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`): the 8 files that the top `axi_crossbar` uses, with their default parameters. License: `MIT`, and `LICENSE` is the upstream one. The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `axi_crossbar`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
