<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# steppermotordrive: context

## What it is

Stepper motor driver with a clock divider and holding control, in VHDL (OpenCores). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/steppermotordrive` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 1 VHDL file; the top is `StepperMotorPorts`. License: `LicenseRef-opencores-terms`.

## Interface

Clock: `clock`.
Inputs: `Direction`, `StepEnable`, `ProvideStaticHolding`.
Outputs: `StepDrive`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with GHDL:

```
ghdl -a -fsynopsys -fexplicit --workdir=<work> rtl/StepperMotorDrive.vhd
ghdl -e -fsynopsys -fexplicit --workdir=<work> StepperMotorPorts
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- The source is VHDL and uses the Synopsys packages STD_LOGIC_ARITH and STD_LOGIC_UNSIGNED; GHDL needs -fsynopsys, and -fexplicit for the comparisons that they make ambiguous.
- OpenFPGA leaves this design out of its IWLS 2005 task because Yosys reads VHDL only with a plugin (GHDL or Verific).
- `constraints/steppermotordrive.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
