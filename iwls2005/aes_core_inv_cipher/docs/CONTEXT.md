<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The fpga-benchmarks Authors -->
# aes_core_inv_cipher: context

## What it is

AES-128 decryption core, the inverse cipher top of OpenCores aes_core. One of the IWLS 2005 benchmark designs, copied unchanged from `openfpga_flow/benchmarks/iwls2005/aes_core` of https://github.com/lnis-uofu/OpenFPGA at revision `b939993e873582fef845a0f5a288f70f4ede63c1`; the core comes from OpenCores. rtl/ has 7 Verilog files; the top is `aes_inv_cipher_top`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `kld`, `ld`, `key`, `text_in`.
Outputs: `done`, `text_out`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s aes_inv_cipher_top -I rtl rtl/aes_cipher_top.v rtl/aes_inv_cipher_top.v rtl/aes_inv_sbox.v rtl/aes_key_expand_128.v rtl/aes_rcon.v rtl/aes_sbox.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the IWLS 2005 set in the OpenFPGA repository.
- `rtl/timescale.v` is read with `` `include`` by the other files, so it is listed as `rtl_other` and not compiled on its own.
- rtl/ also has the encryption top aes_cipher_top, which this top does not use; the design aes_core_cipher has the same files with that top.
- `constraints/aes_core_inv_cipher.sdc` uses `$clk_period_ns` for the clock, with a default of 10 ns that is an assumption, not a figure from the authors.
