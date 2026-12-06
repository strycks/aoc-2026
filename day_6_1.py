import sys
from collections import deque, defaultdict

g = defaultdict(set)
for line in sys.stdin.read().split():
    u, vs = line.split("-")
    u = int(u)
    for v in map(int, vs.split(",")):
        g[u].add(v)
        g[v].add(u)

corners = [u for u, v in g.items() if len(v) == 2]
dist = dict.fromkeys(corners, 0)
q = deque(corners)
while q:
    u = q.popleft()
    for v in g[u]:
        if v not in dist:
            dist[v] = dist[u] + 1
            q.append(v)
print(max(dist, key=lambda k: dist[k]))
