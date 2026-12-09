import sys

seed = []
st = 0
sz = 0
for line in sys.stdin.read().split(sep='\n'):
    if line.strip():
        words = line.split()
        if words[0] == "Seed:":
            seed = [c for c in words[1]]
        elif words[1] == "start:":
            st = int(words[2])
            st += 100000000000000
        else:
            sz = int(words[2])

# st + sz > len -> min character we have to generate is
#
# [1, 1] -> +1 char
# [2, 3] -> +2 char
# [3, 5] -> +3 char
# [k, k + k - 1] -> +k char
#
# k * (k + 1) / 2
# at start we have n char
# after k round, it will be n + k * (k + 1) / 2 char
# n + k * (k + 1) / 2 >= st + sz - 1
# k * (k + 1) / 2 >= st + sz - 1 - n
# k^2 + k >= 2st + 2sz - 2 - 2n
# example: n = 5, st = 60, sz = 8 -> k^2 + k >= 124 -> k >= 11
#
# now we have to get the boundary recursively

n = len(seed)

def bs(st, sz):
    lo = -1
    hi = 1e18
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * (mid + 1) >= 2 * st + 2 * sz - 2 - 2 * n:
            hi = mid
        else:
            lo = mid
    return int(hi)

m = {}

sys.setrecursionlimit(int(1e9))
def find_str(st, sz):
    if (st, sz) in m:
        return m[(st, sz)]
    if st <= n and st + sz - 1 <= n:
        m[(st, sz)] = seed[st - 1:st + sz - 1]
        # print(st, sz, m[(st, sz)])
        return m[(st, sz)]
    lb, rb = bs(st, 1), bs(st, sz)
    rlb = n + lb * (lb + 1) // 2 - lb + 1 if lb != 0 else 1
    rrb = n + rb * (rb + 1) // 2
    tmp = []
    # [rlb, rrb]
    # [[], [], [], []] -> tmp
    for i in range(lb, rb + 1):
        if i == 0:
            tmp += find_str(st, min(sz, n - st + 1))
        else:
            if lb == rb:
                # rlb st ed rrb
                dr = rrb - (st + sz - 1)
                tmp += reversed(find_str(i + dr, sz))
            elif i == lb:
                rem = st - rlb
                tmp += reversed(find_str(i, i - rem))
            elif i == rb:
                rem = rrb - (st + sz - 1)
                tmp += reversed(find_str(i + rem, i - rem))
            else:
                tmp += reversed(find_str(i, i))
    # print(st, sz, lb, rb, rlb, rrb, tmp)
    m[(st, sz)] = tmp
    return m[(st, sz)]

print("".join(find_str(st, sz)))
