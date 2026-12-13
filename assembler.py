from os import register_at_fork
import sys
import re

reg_instructions = ['add', 'sub', 'mul', 'div',
                'mov', 'ldr', 'str', '',
                'and', 'or', 'not', 'xor',
                'lsh', 'rsh', 'cmp', 'c2']
imm_instructions = ['addi', 'subi', 'muli', 'divi',
                'movi', 'ldi', 'sti', '',
                'andi', 'ori', 'noti', 'xori',
                'lshi', 'rshi', 'cmpi', 'c2i', 'li']
control_instructions = ['nop', 'push', 'pop', 'jmp', 'je', 'jlt', 'hlt']

if(len(sys.argv) != 3):
    print("usage: python3 assembler.py <input_file> <output_file>")
    exit(1)


src_file = sys.argv[1]
dst_file = sys.argv[2]

def parse_reg(reg):
    matches = re.fullmatch(r"r([0-7])", reg)
    if matches:
        reg_num = int(matches.group(1))
        return reg_num
    else:
        print(f"invalid register at line: {num}")
        exit(1)

try:
    labels = {}
    parsed_lines = []
    pc = 0

    with open(src_file, 'r') as f:
        for num, line in enumerate(f, 1):
            line = line.split(';')[0].strip()
            if not line:
                continue

            if ':' in line:
                label, rest = line.split(':', 1)
                label_name = label.strip().lower()
                if not re.fullmatch(r"[a-z_][a-z0-9_]*", label_name):
                    print(f"invalid label '{label_name}' at line: {num}")
                    exit(1)
                if label_name in labels:
                    print(f"duplicate label '{label_name}' at line: {num}")
                    exit(1)
                labels[label_name] = pc

                line = rest.strip()
                if not line:
                    continue

            tokens = re.sub(' +', ' ', line.lower().replace(',', '')).split(' ')
            print(f"{num}, {tokens}")
            instr = tokens[0]

            if instr == '' or instr not in reg_instructions + imm_instructions + control_instructions:
                print(f"invalid istruction at line: {num}")
                exit(1)

            parsed_lines.append((num, tokens))

            pc += 3 if instr == 'li' else 1


    with open(dst_file, 'w') as f_out:

        f_out.write("v2.0 raw\n")

        for num, tokens in parsed_lines:

            instr = tokens[0]

            if instr in reg_instructions + imm_instructions and len(tokens) != 3 or instr == 'hlt' and len(tokens) != 1 or instr in control_instructions and len(tokens) != 2 and instr != 'hlt':
                print(f"invalid number of tokens at line: {num}")
                exit(1)

            if instr in reg_instructions:
                ra = parse_reg(tokens[1])
                rb = parse_reg(tokens[2])

                funct = reg_instructions.index(instr)
                full_instr = (0b11111 << 11) | (ra << 8) | (rb << 5) | (funct)

                f_out.write(f"{full_instr:04x}\n")

            elif instr in imm_instructions:
                ra = parse_reg(tokens[1])

                if tokens[2] in labels:
                    value = labels[tokens[2]]
                else:
                    value = int(tokens[2], 0)

                if instr != 'li':
                    bin_instr = imm_instructions.index(instr)
                    full_instr = (bin_instr << 11) | (ra << 8) | value
                    f_out.write(f"{full_instr:04x}\n")
                else:
                    high = (value >> 8) & 0xff
                    low = value & 0xff

                    movi = (0b00100 << 11) | (ra << 8) | high
                    lshi = (0b01100 << 11) | (ra << 8) | 8
                    ori = (0b01001 << 11) | (ra << 8) | low

                    f_out.write(f"{movi:04x}\n")
                    f_out.write(f"{lshi:04x}\n")
                    f_out.write(f"{ori:04x}\n")


            elif instr in control_instructions:

                if instr == 'nop':
                    f_out.write(f"0x2000\n")
                elif instr == 'hlt':
                    bin_instr = control_instructions.index(instr)
                    full_instr = (1 << 15) |(bin_instr << 11)
                    f_out.write(f"{full_instr:04x}\n")

                elif 'j' in instr:
                    ra = parse_reg(tokens[1])
                    bin_instr = control_instructions.index(instr)
                    full_instr = (1 << 15) | (bin_instr << 11) | (ra << 5)
                    f_out.write(f"{full_instr:04x}\n")

                elif instr in ['pop', 'push']:
                    ra = parse_reg(tokens[1])
                    bin_instr = control_instructions.index(instr)
                    full_instr = (1 << 15) | (bin_instr << 11) | (ra << 8)
                    f_out.write(f"{full_instr:04x}\n")



except FileNotFoundError:
    print(f"'{src_file}' does not exists")
except Exception as e:
    print(f"Error: {e}")
