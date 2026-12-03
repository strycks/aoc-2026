import sys

a = sys.stdin.read().split()
ans = 0
for k in range(1, min(len(a), len(a[0]))):
    for i, s in enumerate(a):
        for j, c in enumerate(s):
            if i + k < len(a) and j + k < len(s) and c == '#':
                ans += 1 if s[j + k] == '#' and a[i + k][j] == '#' and a[i + k][j + k] == '#' else 0
print(ans)
