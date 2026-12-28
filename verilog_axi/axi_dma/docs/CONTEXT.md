<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# axi_dma: context

## What it is

AXI4 DMA engine between an AXI4 memory interface and AXI4-Stream, with descriptor interfaces. A module of verilog-axi by Alex Forencich, copied unchanged at revision `516bd5dadc3365b7f9e225d2af8fe0b8d804fe53`, with every file it instantiates: `rtl/axi_dma.v`, `rtl/axi_dma_rd.v`, `rtl/axi_dma_wr.v`. It is built with the default parameters of `axi_dma`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `s_axis_read_desc_addr`, `s_axis_read_desc_len`, `s_axis_read_desc_tag`, `s_axis_read_desc_id`, `s_axis_read_desc_dest`, `s_axis_read_desc_user`, `s_axis_read_desc_valid`, `m_axis_read_data_tready`, `s_axis_write_desc_addr`, `s_axis_write_desc_len` and 23 more.
Outputs: `s_axis_read_desc_ready`, `m_axis_read_desc_status_tag`, `m_axis_read_desc_status_error`, `m_axis_read_desc_status_valid`, `m_axis_read_data_tdata`, `m_axis_read_data_tkeep`, `m_axis_read_data_tvalid`, `m_axis_read_data_tlast`, `m_axis_read_data_tid`, `m_axis_read_data_tdest` and 34 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s axi_dma rtl/axi_dma.v rtl/axi_dma_rd.v rtl/axi_dma_wr.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/axi_dma/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream; here they are all in `rtl/`.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- `constraints/axi_dma.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the author.
