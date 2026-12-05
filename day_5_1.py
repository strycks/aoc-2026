def make_op(op):
    if len(op) == 3:
        return lambda x: x * 10 + int(op[1])
    if op[1] == "*":
        return lambda x: x * int(op[2])
    if op[1] == "/":
        return lambda x: x // int(op[2])
    if op == "[oct]":
        return lambda x: int(format(x, "o"))
    if op == "[bksp]":
        return lambda x: x // 10
    return lambda x: int(str(x).replace(op[1], op[4]))

import sys

funcs = [make_op(op) for op in sys.stdin.read().split()]
nums = {0}
for _ in range(3):
    nums |= {f(x) for x in nums for f in funcs}

print(sum(nums))
