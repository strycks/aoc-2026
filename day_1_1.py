import sys

m = {}
for num in sys.stdin:
    x = int(num)
    m[x] = m.get(x, 0) + 1
a = []
for k, v in m.items():
    a.append((k, v))
a.sort(key=lambda x: -x[1])
print(a[0][0] * a[1][0] * a[2][0])
