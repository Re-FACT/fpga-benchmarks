<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axi_vfifo: context

## What it is

AXI4-Stream virtual FIFO that buffers in external memory through AXI4. A module of verilog-axi by Alex Forencich, copied unchanged at revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`, with every file it instantiates: `rtl/axi_vfifo.v`, `rtl/axi_vfifo_dec.v`, `rtl/axi_vfifo_enc.v`, `rtl/axi_vfifo_raw.v`, `rtl/axi_vfifo_raw_rd.v`, `rtl/axi_vfifo_raw_wr.v`. It is built with the default parameters of `axi_vfifo`. License: `MIT`.

## Interface

Clocks: `clk`, `s_axis_clk`, `m_axis_clk`, `m_axi_clk`.
Reset: `rst`, `s_axis_rst`, `m_axis_rst`, `m_axi_rst`, `cfg_reset`.
Inputs: `s_axis_tdata`, `s_axis_tkeep`, `s_axis_tvalid`, `s_axis_tlast`, `s_axis_tid`, `s_axis_tdest`, `s_axis_tuser`, `m_axis_tready`, `m_axi_awready`, `m_axi_wready` and 12 more.
Outputs: `s_axis_rst_out`, `s_axis_tready`, `m_axis_rst_out`, `m_axis_tdata`, `m_axis_tkeep`, `m_axis_tvalid`, `m_axis_tlast`, `m_axis_tid`, `m_axis_tdest`, `m_axis_tuser` and 30 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s axi_vfifo rtl/axi_vfifo.v rtl/axi_vfifo_dec.v rtl/axi_vfifo_enc.v rtl/axi_vfifo_raw.v rtl/axi_vfifo_raw_rd.v rtl/axi_vfifo_raw_wr.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/axi_vfifo/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Yosys rejects the $error calls in the parameter checks of axi_vfifo_dec.v (initial block), also with read_verilog -sv; Icarus Verilog and Verilator read it.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- `constraints/axi_vfifo.sdc` uses `$clk_period_ns` for every clock, with a default of 10 ns that is an assumption, not a figure from the author.
