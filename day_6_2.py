import sys
from collections import deque, defaultdict

g = defaultdict(set)
for line in sys.stdin.read().split():
    u, vs = line.split("-")
    u = int(u)
    for v in map(int, vs.split(",")):
        g[u].add(v)
        g[v].add(u)

# construct d1, d2, d3, d4 corresponding to distance from corner 1, 2, 3, 4
# build the matrix from these

corners = [u for u, v in g.items() if len(v) == 2]

def bfs(src):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

dist = {c: bfs(c) for c in corners}
cA = corners[0]
cB = min([c for c in corners if c != cA], key=lambda c: dist[cA][c])
L = dist[cA][cB]
matrix = [[0] * (L + 1) for _ in range(L + 1)]
coords = {}
for x in dist[cA]:
    dA = dist[cA][x]
    dB = dist[cB][x]
    # let x(r, c)
    # r + c = dA
    # r + L - c = dB
    # -> 2r + L = dA + dB
    # -> r = (dA + dB - L) / 2
    # -> c = dA - r
    r = (dA + dB - L) // 2
    c = dA - r
    matrix[r][c] = x
    coords[x] = (r, c)

rotate = lambda x, y: (y, L - x)
mirror = lambda x, y: (L - x, y)

# rotate around (L / 2, L / 2)
# l = L / 2
# (r, c)
# (r - l, c - l)
# (c - l, l - r)
# (c, 2l - r)
# (0, 0) (1, 1)
# -> (-1, -1) -> (-1, 1) -> (0, 2)

focus = [1, 2, 3, 2026]
for _ in range(2):
    for _ in range(4):
        dx = 47 - coords[1][0]
        dy = 30 - coords[1][1]
        c2 = (coords[2][0] + dx, coords[2][1] + dy)
        c3 = (coords[3][0] + dx, coords[3][1] + dy)
        if c2 == (29, 59) and c3 == (56, 35):
            print(coords[2026][0] + dx, coords[2026][1] + dy, sep=",")
            break
        for c in focus:
            coords[c] = rotate(*coords[c])
    for c in focus:
        coords[c] = mirror(*coords[c])
