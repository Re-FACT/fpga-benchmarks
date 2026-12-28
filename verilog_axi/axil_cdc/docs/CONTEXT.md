<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axil_cdc: context

## What it is

AXI4-Lite clock domain crossing. A module of verilog-axi by Alex Forencich, copied unchanged at revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`, with every file it instantiates: `rtl/axil_cdc.v`, `rtl/axil_cdc_rd.v`, `rtl/axil_cdc_wr.v`. It is built with the default parameters of `axil_cdc`. License: `MIT`.

## Interface

Clocks: `s_clk`, `m_clk`.
Reset: `s_rst`, `m_rst`.
Inputs: `s_axil_awaddr`, `s_axil_awprot`, `s_axil_awvalid`, `s_axil_wdata`, `s_axil_wstrb`, `s_axil_wvalid`, `s_axil_bready`, `s_axil_araddr`, `s_axil_arprot`, `s_axil_arvalid` and 9 more.
Outputs: `s_axil_awready`, `s_axil_wready`, `s_axil_bresp`, `s_axil_bvalid`, `s_axil_arready`, `s_axil_rdata`, `s_axil_rresp`, `s_axil_rvalid`, `m_axil_awaddr`, `m_axil_awprot` and 9 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s axil_cdc rtl/axil_cdc.v rtl/axil_cdc_rd.v rtl/axil_cdc_wr.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/axil_cdc/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- `constraints/axil_cdc.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the author.
