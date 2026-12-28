# fpga-benchmarks

Benchmark designs for evaluating FPGA and eFPGA architectures and CAD flows. The designs do not depend on a device, a vendor or a tool: every design is one directory in the format defined by the design-directory specification, so any flow can read it and any tool can check it.

## Dashboard

The designs can be searched and filtered on the [dashboard](https://re-fact.github.io/fpga-benchmarks/). It is built from the `design.json` files on every push to `main`. To build it locally:

```
python3 dashboard/build.py _site
```

## Design directories

A design directory holds everything that belongs to one design: the RTL, the timing constraints in SDC format, optional testbenches and memory initialization files, and a manifest, `design.json`, that says what each file is and which module is the top. The format is defined in [`openspec/specs/design-directory/spec.md`](openspec/specs/design-directory/spec.md) and the manifest has a JSON Schema in [`design.schema.json`](openspec/specs/design-directory/design.schema.json).

```
<design_name>/
  rtl/                 design files, with include/ and mem_init/ as needed
  constraints/         SDC constraints
  tb/                  testbenches (optional)
  docs/CONTEXT.md      notes about the design and how to verify it
  README.md            where the design comes from
  design.json          manifest
  CHECKSUMS.sha256     SHA-256 of every file
  LICENSE              license text of the original source, when copied
```

A design that was copied from another project keeps its source files unchanged. Its manifest records the upstream URL and revision (`origin`) and its license, and its `LICENSE` file is the upstream one. Check the license of each design before you use it: licenses differ between designs.

## Checking a design

`check_design.py` needs only Python 3.8 or later:

```
python3 openspec/specs/design-directory/check_design.py <suite>/<design>
```

It prints one line per problem and exits with 1 when there is an error. To check every design of the repository:

```
for d in */*/; do python3 openspec/specs/design-directory/check_design.py "$d" || echo "FAILED: $d"; done
```

## Suites

Suites are added one at a time; each suite is a top-level directory of design directories.

- [`processors/`](processors): RISC-V processor cores: picorv32, picosoc, serv and ibex.
- [`vtr_benchmarks/`](vtr_benchmarks): the 22 circuits of the VTR benchmark set, copied from the Verilog-to-Routing project.
- [`koios_benchmarks/`](koios_benchmarks): the 31 Koios deep-learning benchmarks, copied from the Verilog-to-Routing project.
- [`crypto/`](crypto): cryptographic cores: aes, sha256, chacha, modexp (copied from Secworks) and speck, present, keccak, ascon (written for this repository, with known-answer testbenches).
- [`iwls2005/`](iwls2005): 22 designs of the IWLS 2005 benchmark set (OpenCores cores), copied from the OpenFPGA repository; aes_core and des each give two designs, one per top. The PCI bridge is not in it yet: it has more RTL files than the specification allows.
- [`mcnc_big20/`](mcnc_big20): the 20 large MCNC circuits that OpenFPGA uses, each as Verilog, as a BLIF netlist and with its switching activity, copied from the OpenFPGA repository.
- [`epfl/`](epfl): the 20 circuits of the EPFL Combinational Benchmark Suite (10 arithmetic, 10 random/control), as Verilog and BLIF, copied from lsils/benchmarks; hyp is BLIF only, as its Verilog is over the size limit.
- [`verilog_ethernet/`](verilog_ethernet): 8 tops of Alex Forencich's verilog-ethernet: 1G and 10G/25G MACs with FIFOs, the 10G BASE-R PHY, the UDP/IP stacks and the PTP clock, each with the files it uses.
- [`verilog_axi/`](verilog_axi): 10 tops of Alex Forencich's verilog-axi: AXI and AXI-Lite crossbars and interconnect, DMA engines, RAM, FIFOs, a virtual FIFO, a clock-domain crossing and a width adapter.
