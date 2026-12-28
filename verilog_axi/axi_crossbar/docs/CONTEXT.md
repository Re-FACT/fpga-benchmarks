<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axi_crossbar: context

## What it is

AXI4 crossbar, 4 masters by 4 slaves, 32-bit data and address, with register slices. A module of verilog-axi by Alex Forencich, copied unchanged at revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`, with every file it instantiates: `rtl/arbiter.v`, `rtl/axi_crossbar.v`, `rtl/axi_crossbar_addr.v`, `rtl/axi_crossbar_rd.v`, `rtl/axi_crossbar_wr.v`, `rtl/axi_register_rd.v`, `rtl/axi_register_wr.v`, `rtl/priority_encoder.v`. It is built with the default parameters of `axi_crossbar`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `s_axi_awid`, `s_axi_awaddr`, `s_axi_awlen`, `s_axi_awsize`, `s_axi_awburst`, `s_axi_awlock`, `s_axi_awcache`, `s_axi_awprot`, `s_axi_awqos`, `s_axi_awuser` and 32 more.
Outputs: `s_axi_awready`, `s_axi_wready`, `s_axi_bid`, `s_axi_bresp`, `s_axi_buser`, `s_axi_bvalid`, `s_axi_arready`, `s_axi_rid`, `s_axi_rdata`, `s_axi_rresp` and 34 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s axi_crossbar rtl/arbiter.v rtl/axi_crossbar.v rtl/axi_crossbar_addr.v rtl/axi_crossbar_rd.v rtl/axi_crossbar_wr.v rtl/axi_register_rd.v rtl/axi_register_wr.v rtl/priority_encoder.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/axi_crossbar/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- `constraints/axi_crossbar.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the author.
