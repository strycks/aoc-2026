import sys

def make_op(op):
    if len(op) == 3:
        d = int(op[1])
        return lambda x: x * 10 + d
    if op[1] == "*":
        d = int(op[2])
        return lambda x: x * d
    if op[1] == "/":
        d = int(op[2])
        return lambda x: x // d
    if op == "[oct]":
        return lambda x: int(format(x, "o"))
    if op == "[bksp]":
        return lambda x: x // 10
    s, t = op[1], op[4]
    return lambda x: int(str(x).replace(s, t))

funcs = [make_op(op) for op in sys.stdin.read().split()]
nums = {0}
st = [0]
while len(st):
    cur = st.pop()
    for f in funcs:
        newcur = f(cur)
        if newcur not in nums and newcur < 10000:
            nums.add(newcur)
            st.append(newcur)

print(sum(nums))
