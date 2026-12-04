import sys

#    o??v???y
#    1  4   8
# k5 1 34 6 8

total = 0
for line in sys.stdin.read().split():
    n = len(line)
    ans = 1e9
    for k in range(1, n + 1):
        s = ['?'] * n
        inv = False
        for i, c in enumerate(line):
            if c != '?' and not inv:
                for j in range(i % k, n, k):
                    if s[j] != '?' and s[j] != c:
                        inv = True
                        break
                    s[j] = c
        if not inv:
            ans = k
            break
    total += ans
print(total)
