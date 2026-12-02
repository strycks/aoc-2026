import sys
from collections import Counter

line = sys.stdin.read().strip()
next = {}
model = "roygbv"
for i, c in enumerate(model):
    next[(c, c)] = 6
    for j, d in enumerate(model):
        if (c, d) not in next and i < j:
            next[(c, d)] = j - i
            next[(d, c)] = i - j + 6
cnt = Counter(c for c in line)
prev = 'r'
ans = 0
model = "rvbgyo"
for i, c in enumerate(model):
    if cnt[c] != 0:
        ans += next[(prev, c)]
        ans += 6 * (cnt[c] - 1)
        prev = c
print(ans)
