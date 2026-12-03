import sys

a = sys.stdin.read().split()
n, m = len(a), len(a[0])
ans = sum(x == y == p == q == '#' for k in range(1, min(n, m)) for s, t in zip(a, a[k:]) for x, y, p, q in zip(s, s[k:], t, t[k:]))
print(ans)
