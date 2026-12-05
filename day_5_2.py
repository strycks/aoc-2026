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
callStack = [(0, 0)]
while len(callStack):
    cur, op = callStack.pop()
    nums.add(cur)
    if op >= len(funcs):
        continue
    newcur = funcs[op](cur)
    callStack.append((cur, op + 1))
    if (newcur >= 10000 or newcur in nums):
        continue
    callStack.append((newcur, 0))

print(sum(nums))
