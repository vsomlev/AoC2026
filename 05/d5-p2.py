def cap(old_value, new_value):
    return old_value if new_value>9999 else new_value

def parse_cmd(cmd):
    if cmd=="bksp": return lambda x: x // 10
    if cmd=="oct": return lambda x: cap(x, int(oct(x)[2:]))
    if "/" in cmd: return lambda x: x//int(cmd[1:])
    if "*" in cmd: return lambda x: cap(x, x*int(cmd[1:]))
    if "->" in cmd:
        a, b = cmd.split("->")
        return lambda x: int(str(x).replace(a, b))
    return lambda x: cap(x, x*10+int(cmd))

def parse_cmds(cmds_text):
    cmd_strings = cmds_text.replace('[','').replace(']','').split(' ')
    return list(map(parse_cmd, cmd_strings))

def start_loop(cmds_text):
    cmds = parse_cmds(cmds_text)
    numbers_found = {0}
    numbers_todo = [0]
    while numbers_todo:
        a = numbers_todo.pop()
        for cmd in cmds:
            b = cmd(a)
            if b not in numbers_found:
                numbers_found.add(b)
                numbers_todo.append(b)
    return sum(numbers_found)

print("Result", start_loop("[9] [*9] [/2] [1->9] [oct] [bksp]"), "expected 35332647")
print("Result", start_loop("[1->9] [oct] [*9] [3] [0->9] [bksp] [/2] [*8] [7]"), "expected 40426197")
