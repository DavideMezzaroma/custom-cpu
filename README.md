# 16-bit CPU
A small custom 16-bit CPU designed and built in Digital. The CPU uses a basic Von Neumann architecture.

The design is currently work in progress: most of the arithmetic, logical and basic control flow operation have been implemented. Memory access instruction and the stack are still being developed.

![Alt text](./images/circuit.png)

## Architecture

| Component | Design |
| --- | --- |
| Architecture | Von Neumann |
| Instruction width | 16 bits |
| General-purpose registers | 8 registers (`R0`–`R7`), each 16 bits wide |
| `R0` | Hardwired to zero |
| Program counter | Dedicated 16-bit register |
| ALU | 16-bit arithmetic, logical, shift, and comparison operations |
| Flags | External flag register with `ZF`, `NF`, and `OVF` |
| RAM address size | 16 bits |
| RAM data size | 16 bits |

## Registers and flags
- `R0` always reads as zero and is intended for operations that need a constant zero value or a discarded result.
- `R1`–`R7` are general-purpose registers.
- `PC` is separate register file and holds the address of the next instruction to fetch.
- The flags are stored outside the ALU, inside a dedicated register. The current flag set is:
  - `ZF` — Zero Flag
  - `NF` — Negative Flag
  - `OVF` — Signed overflow flag (not currently used)
  `CMP` is the explicit comparison instruction and updates the comparison flags. The ALU has an overflow output, but that output is not currently connected to further CPU control logic. A carry flag is not currently implemented

## Instruction formats
All instructions are exactly 16 bits wide.

### Register format
Register operations use the shared opcode 11111. The FUNCT field selects the operation.

|    OPCODE    |   RegA    |   RegB   |      FUNCT       |
| --- | --- | --- | --- |
| 5 bits | 3 bits | 3 bits | 5 bits |

### Immediate format
Immediate instructions use the opcode field to select the operation and an immediate that gets sign extended

|    OPCODE    |   RegA    |   Immediate       |
| --- | --- | --- |
| 5 bits | 3 bits | 8 bits  |

## Instruction Set

### Register instructions

OPCODE: 11111 - FUNCT: 000XX
- ADD
- SUB
- MUL
- DIV

OPCODE: 11111 - FUNCT: 001XX
- MOV
- LDR [^1]
- STR [^1]

OPCODE: 11111 - FUNCT: 010XX
- AND
- OR
- NOT
- XOR

OPCODE: 11111 - FUNCT: 011XX
- LSH
- RSH
- CMP
- C2

OPCODE: 10XXX
- LDI 001 [^2]
- STI 010 [^2]
- JMP 011
- JE  100
- JLT 101
- HLT 110
- NOP 111 [^3]

### Immediate instructions

OPCODE: 000XX
- ADDI
- SUBI
- MULI
- DIVI

OPCODE: 001XX
- MOVI
- LDI [^1]
- STI [^1]

OPCODE: 010XX
- ANDI
- ORI
- NOTI
- XORI

OPCODE: 011XX
- LSHI
- RSHI
- CMPI
- C2I


## Running the CPU
The project requires the Digital logic simulator to be installed

The CPU.dig and CPU_TEST.dig files both contain the same architecture. Th former comes with programmable ROM (a .hex file can be imported and interpreted as instructions for the CPU), while the latter has direct input on the instruction that need to be inserted by hand (used mostly for testing and not running a program).

## TODO
- [ ] Add `PUSH` and `POP`, together with a dedicated stack pointer and stack handling.
- [ ] Add `CALL` and `RET`. `CALL` should save the return address on the stack, and `RET` should restore it to the `PC`.
- [ ] Replace the dedicated `NOP` instruction with `ADDI R0, 0` (since `R0` is hardwired to zero, this instruction has no effect, exactly like `NOP`).
- [ ] Split and rename the memory instructions into `LDR` / `LDI` and `STR` / `STI`, distinguishing register-based addresses from immediate addresses.


[^1]: To be implemented

[^2]: To be changed

[^3]: To be removed
