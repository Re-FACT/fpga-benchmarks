<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# udp_complete: context

## What it is

Complete UDP/IP stack with ARP for an 8-bit (1G) datapath. A module of verilog-ethernet by Alex Forencich, copied unchanged at revision `77320a9471d19c7dd383914bc049e02d9f4f1ffb`, with every file it instantiates: `lib/axis/rtl/arbiter.v`, `lib/axis/rtl/axis_fifo.v`, `lib/axis/rtl/priority_encoder.v`, `rtl/arp.v`, `rtl/arp_cache.v`, `rtl/arp_eth_rx.v`, `rtl/arp_eth_tx.v`, `rtl/eth_arb_mux.v`, `rtl/ip.v`, `rtl/ip_arb_mux.v`, `rtl/ip_complete.v`, `rtl/ip_eth_rx.v`, `rtl/ip_eth_tx.v`, `rtl/lfsr.v`, `rtl/udp.v`, `rtl/udp_checksum_gen.v`, `rtl/udp_complete.v`, `rtl/udp_ip_rx.v`, `rtl/udp_ip_tx.v`. It is built with the default parameters of `udp_complete`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `s_eth_hdr_valid`, `s_eth_dest_mac`, `s_eth_src_mac`, `s_eth_type`, `s_eth_payload_axis_tdata`, `s_eth_payload_axis_tvalid`, `s_eth_payload_axis_tlast`, `s_eth_payload_axis_tuser`, `m_eth_hdr_ready`, `m_eth_payload_axis_tready` and 35 more.
Outputs: `s_eth_hdr_ready`, `s_eth_payload_axis_tready`, `m_eth_hdr_valid`, `m_eth_dest_mac`, `m_eth_src_mac`, `m_eth_type`, `m_eth_payload_axis_tdata`, `m_eth_payload_axis_tvalid`, `m_eth_payload_axis_tlast`, `m_eth_payload_axis_tuser` and 63 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s udp_complete rtl/arbiter.v rtl/arp.v rtl/arp_cache.v rtl/arp_eth_rx.v rtl/arp_eth_tx.v rtl/axis_fifo.v rtl/eth_arb_mux.v rtl/ip.v rtl/ip_arb_mux.v rtl/ip_complete.v rtl/ip_eth_rx.v rtl/ip_eth_tx.v rtl/lfsr.v rtl/priority_encoder.v rtl/udp.v rtl/udp_checksum_gen.v rtl/udp_complete.v rtl/udp_ip_rx.v rtl/udp_ip_tx.v
```

There is no testbench in this directory. Upstream tests the module with cocotb (Python) in `tb/udp_complete/`, which needs cocotb and its bus models; it is not copied.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The files were flat in `rtl/` upstream and in `lib/axis/rtl/` (verilog-axis); here they are all in `rtl/`.
- Yosys 0.62 did not finish elaborating this design within 5 minutes when this directory was made: lfsr.v computes its masks with constant functions that are slow to evaluate. Icarus Verilog and Verilator read it at once.
- Upstream is deprecated: its README says that https://github.com/fpganinja/taxi supersedes it.
- Upstream has vendor constraint scripts for the clock-domain crossings (`syn/vivado/*.tcl`, `syn/quartus*/*.sdc`); they name vendor cells and are not copied.
- `constraints/udp_complete.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the author.
