import sys

line = sys.stdin.read().strip()
next = {}
model = "roygbv"
for i, c in enumerate(model):
    next[(c, c)] = 6
    for j, d in enumerate(model):
        if (c, d) not in next and i < j:
            next[(c, d)] = j - i
            next[(d, c)] = i - j + 6
prev = 'r'
ans = 0
for c in line:
    ans += next[(prev, c)]
    prev = c
print(ans)
