from math import floor
from itertools import product

def parse_cmd(cmd):
    if cmd=="bksp": return lambda x: x // 10
    if cmd=="oct": return lambda x: int(oct(x)[2:])
    if "/" in cmd: return lambda x: x//int(cmd[1:])
    if "*" in cmd: return lambda x: x*int(cmd[1:])
    if "->" in cmd:
        a, b = cmd.split("->")
        return lambda x: int(str(x).replace(a, b))
    return lambda x: x*10+int(cmd)

def get_all_programs(cmds_text, prog_len=3):
    cmds = cmds_text.replace('[','').replace(']','').split(' ')
    all_programs = []
    for i in range(1, prog_len+1):
        for j in product(cmds, repeat=i):
            all_programs.append(j)
    return all_programs

def run_program(prg):
    i = 0
    for step in prg:
        i = parse_cmd(step)(i)
    return i

def run_all_programs(cmds_text):
    programs = get_all_programs(cmds_text)
    return sum(set(map(run_program, programs)))

print("Result", run_all_programs("[9] [*9] [/2] [1->9] [oct] [bksp]"), "expected 4268")
print("Result", run_all_programs("[1->9] [oct] [*9] [3] [0->9] [bksp] [/2] [*8] [7]"), "expected 27409")
