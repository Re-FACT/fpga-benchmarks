<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# ethernet

10/100 Ethernet MAC with WISHBONE master and slave interfaces and MII management (OpenCores ethmac).

An IWLS 2005 benchmark design, copied from https://github.com/lnis-uofu/OpenFPGA (`openfpga_flow/benchmarks/iwls2005/ethernet`, revision `b939993e873582fef845a0f5a288f70f4ede63c1`); the core comes from OpenCores. License: `LGPL-2.1-or-later`. The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `eth_top`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
