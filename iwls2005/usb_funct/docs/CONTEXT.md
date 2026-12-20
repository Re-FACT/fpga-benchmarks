<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# usb_funct: context

## What it is

USB 1.1 function core with UTMI and WISHBONE interfaces (OpenCores usb). One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/usb_funct` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 16 Verilog files; the top is `usbf_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clocks: `clk_i`, `phy_clk_pad_i`.
Reset: `rst_i`.
Inputs: `wb_addr_i`, `wb_data_i`, `wb_we_i`, `wb_stb_i`, `wb_cyc_i`, `dma_ack_i`, `resume_req_i`, `TxReady_pad_i`, `RxValid_pad_i`, `RxActive_pad_i` and 6 more.
Outputs: `wb_data_o`, `wb_ack_o`, `inta_o`, `intb_o`, `dma_req_o`, `susp_o`, `phy_rst_pad_o`, `DataOut_pad_o`, `TxValid_pad_o`, `XcvSelect_pad_o` and 9 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s usbf_top -I rtl rtl/usbf_crc16.v rtl/usbf_crc5.v rtl/usbf_ep_rf.v rtl/usbf_ep_rf_dummy.v rtl/usbf_idma.v rtl/usbf_mem_arb.v rtl/usbf_pa.v rtl/usbf_pd.v rtl/usbf_pe.v rtl/usbf_pl.v rtl/usbf_rf.v rtl/usbf_top.v rtl/usbf_utmi_if.v rtl/usbf_utmi_ls.v rtl/usbf_wb.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/usbf_defines.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- usbf_pl.v uses send_zero_length without declaring it; Verilog declares it implicitly and Yosys warns.
- `constraints/usb_funct.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the authors.
