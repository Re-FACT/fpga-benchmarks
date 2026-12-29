// SPDX-License-Identifier: Apache-2.0
// Copyright 2026 The fpga-benchmarks Authors
//
// Models of the VTR memory primitives, which the VTR circuits instantiate and do not define.
// Written so that XST infers block RAM. Every instance in the circuits sets ADDR_WIDTH and
// DATA_WIDTH.

module single_port_ram #(
  parameter ADDR_WIDTH = 1,
  parameter DATA_WIDTH = 1
) (
  input                       clk,
  input      [ADDR_WIDTH-1:0] addr,
  input      [DATA_WIDTH-1:0] data,
  input                       we,
  output reg [DATA_WIDTH-1:0] out
);
  reg [DATA_WIDTH-1:0] ram [0:(1 << ADDR_WIDTH)-1];

  always @(posedge clk) begin
    if (we)
      ram[addr] <= data;
    out <= ram[addr];
  end
endmodule

module dual_port_ram #(
  parameter ADDR_WIDTH = 1,
  parameter DATA_WIDTH = 1
) (
  input                       clk,
  input      [ADDR_WIDTH-1:0] addr1,
  input      [ADDR_WIDTH-1:0] addr2,
  input      [DATA_WIDTH-1:0] data1,
  input      [DATA_WIDTH-1:0] data2,
  input                       we1,
  input                       we2,
  output reg [DATA_WIDTH-1:0] out1,
  output reg [DATA_WIDTH-1:0] out2
);
  reg [DATA_WIDTH-1:0] ram [0:(1 << ADDR_WIDTH)-1];

  always @(posedge clk) begin
    if (we1)
      ram[addr1] <= data1;
    out1 <= ram[addr1];
  end

  always @(posedge clk) begin
    if (we2)
      ram[addr2] <= data2;
    out2 <= ram[addr2];
  end
endmodule
