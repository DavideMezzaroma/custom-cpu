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
                'lshi', 'rshi', 'cmpi', 'c2i']
control_instructions = ['push', 'pop', 'jmp', 'je', 'jlt', 'hlt']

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

    with open(src_file, 'r') as f, open(dst_file, 'w') as f_out:

        f_out.write("v2.0 raw\n")

        for num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith(';'):
                continue

            tokens = re.sub(' +', ' ', line.lower().replace(',', '')).split(' ')

            #print(f"{num}, {tokens}")
            instr = tokens[0]
            if instr not in reg_instructions + imm_instructions + control_instructions:
                print(f"invalid istruction at line: {num}")
                exit(1)
            if instr in reg_instructions + imm_instructions and len(tokens) != 3 or instr == 'hlt' and len(tokens) != 1 or instr in control_instructions and len(tokens) != 2 and instr != 'hlt':
                print(f"invalid number of tokens at line: {num}")
                exit(1)

            if instr in reg_instructions:
                ra = '{0:03b}'.format(parse_reg(tokens[1]))
                rb = '{0:03b}'.format(parse_reg(tokens[2]))

                bin_instr = '{0:05b}'.format(0b11111)
                funct = '{0:05b}'.format(reg_instructions.index(instr))
                full_instr = '{0:04x}'.format(int(str(bin_instr) + str(ra) + str(rb) + str(funct), 2))

                f_out.write(f"{full_instr}\n")

            elif instr in imm_instructions:
                ra = '{0:03b}'.format(parse_reg(tokens[1]))
                imm = '{0:08b}'.format(int(tokens[2]))

                bin_instr = '{0:05b}'.format(imm_instructions.index(instr))
                full_instr = '{0:04x}'.format(int(str(bin_instr) + str(ra) + str(imm), 2))

                f_out.write(f"{full_instr}\n")


            elif instr in control_instructions and instr != 'hlt':
                ra = '{0:03b}'.format(parse_reg(tokens[1]))
                reg_pad = '{0:03b}'.format(0)
                final_pad = '{0:05b}'.format(0)

                bin_instr = '{0:04b}'.format(control_instructions.index(instr) + 1)

                if 'j' in instr:
                    full_instr = '{0:04x}'.format(int(str(1) + str(bin_instr) + reg_pad + str(ra) + final_pad, 2))
                    f_out.write(f"{full_instr}\n")
                elif instr in ['pop', 'push']:
                    full_instr = '{0:04x}'.format(int(str(1) + str(bin_instr) + str(ra) + reg_pad + final_pad, 2))
                    f_out.write(f"{full_instr}\n")
            else:
                pad = '{0:011b}'.format(0)
                bin_instr = '{0:04b}'.format(control_instructions.index(instr) + 1)

                full_instr = '{0:04x}'.format(int(str(1) + str(bin_instr) + pad, 2))
                f_out.write(f"{full_instr}\n")


except FileNotFoundError:
    print(f"'{src_file}' does not exists")
except Exception as e:
    print(f"Error: {e}")
