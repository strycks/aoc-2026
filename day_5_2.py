def toOctal(num):
    oct = []
    while num > 0:
        oct.append(num % 8)
        num = num // 8
    return int("".join(str(x) for x in reversed(oct))) if len(oct) else 0

def apply(num, op):
    if op == "[]":
        return num
    if len(op) == 3:
        return num * 10 + int(op[1])
    if op[1] == "*":
        return num * int(op[2])
    if op[1] == "/":
        return num // int(op[2])
    if op == "[oct]":
        return toOctal(num)
    if op == "[bksp]":
        return num // 10
    return int(str(num).replace(op[1], op[4]))

import sys

ops = sys.stdin.read().split()
ops.append("[]")
nums = {0}
callStack = [(0, 0)]
while len(callStack):
    cur, op = callStack.pop()
    if op >= len(ops):
        continue
    newcur = apply(cur, ops[op])
    callStack.append((cur, op + 1))
    if (newcur >= 10000 or newcur in nums):
        continue
    nums.add(newcur)
    callStack.append((newcur, 0))

print(sum(nums))
