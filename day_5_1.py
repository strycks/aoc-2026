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
nums = set()
prevnums = []
num = 0
for i in ops:
    prevnums.append(num)
    num = apply(num, i)
    for j in ops:
        prevnums.append(num)
        num = apply(num, j)
        for k in ops:
            prevnums.append(num)
            num = apply(num, k)
            nums.add(num)
            num = prevnums.pop()
        num = prevnums.pop()
    num = prevnums.pop()

print(sum(nums))
