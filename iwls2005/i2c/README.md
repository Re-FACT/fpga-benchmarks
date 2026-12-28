<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# i2c

I2C master controller with WISHBONE interface (OpenCores i2c).

An IWLS 2005 benchmark design, copied from https://github.com/lnis-uofu/OpenFPGA (`openfpga_flow/benchmarks/iwls2005/i2c`, revision `b939993e873582fef845a0f5a288f70f4ede63c1`); the core comes from OpenCores. License: `LicenseRef-opencores-unrestricted`. The timing constraints and the documentation were written for fpga-benchmarks under the Apache License 2.0.

Top module: `i2c_master_top`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
