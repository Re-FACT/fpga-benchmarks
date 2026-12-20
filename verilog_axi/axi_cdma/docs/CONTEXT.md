<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axi_cdma: context

## What it is

AXI4 central DMA for memory-to-memory copies. A module of verilog-axi by Alex Forencich, copied unchanged at revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`, with every file it instantiates: `rtl/axi_cdma.v`. It is built with the default parameters of `axi_cdma`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `s_axis_desc_read_addr`, `s_axis_desc_write_addr`, `s_axis_desc_len`, `s_axis_desc_tag`, `s_axis_desc_valid`, `m_axi_awready`, `m_axi_wready`, `m_axi_bid`, `m_axi_bresp`, `m_axi_bvalid` and 7 more.
Outputs: `s_axis_desc_ready`, `m_axis_desc_status_tag`, `m_axis_desc_status_error`, `m_axis_desc_status_valid`, `m_axi_awid`, `m_axi_awaddr`, `m_axi_awlen`, `m_axi_awsize`, `m_axi_awburst`, `m_axi_awlock` and 18 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s axi_cdma rtl/axi_cdma.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/axi_cdma/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- `constraints/axi_cdma.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the author.
