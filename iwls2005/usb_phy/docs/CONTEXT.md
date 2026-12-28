<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# usb_phy: context

## What it is

USB 1.1 transceiver (PHY) with a UTMI interface (OpenCores usb_phy). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/usb_phy` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 4 Verilog files; the top is `usb_phy`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `phy_tx_mode`, `rxd`, `rxdp`, `rxdn`, `DataOut_i`, `TxValid_i`.
Outputs: `usb_rst`, `txdp`, `txdn`, `txoe`, `TxReady_o`, `RxValid_o`, `RxActive_o`, `RxError_o`, `DataIn_o`, `LineState_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s usb_phy -I rtl rtl/usb_phy.v rtl/usb_rx_phy.v rtl/usb_tx_phy.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- `constraints/usb_phy.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
