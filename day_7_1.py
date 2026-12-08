import sys
from collections import defaultdict, deque

pos = {}
info = defaultdict(list)

# so for vertice u, to find it, we have to find v and t if not tuple
#                               we have to find z if the code is (x, y)

for line in sys.stdin.read().split(sep="\n"):
    if line.strip():
        parts = line.split()
        if parts[2] == 'at':
            pos[parts[0]] = tuple(x for x in map(int, parts[3].split(sep=",")))
        elif parts[2] == 'between':
            u, v, t = parts[0], parts[3], parts[5]
            info[u].append(v)
            info[u].append(t)
        else:
            u, v = parts[0], parts[4]
            d = tuple(x for x in map(int, parts[2].split(sep=",")))
            info[u].append((v, d))

def find_shovel(point):
    if point in pos:
        return pos[point]
    if len(info[point]) == 2:
        pos1, pos2 = find_shovel(info[point][0]), find_shovel(info[point][1])
        posp = ((pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2)
        pos[point] = posp
        return posp
    if len(info[point]) == 1:
        des, diff = info[point][0]
        posf = find_shovel(des)
        posp = ((posf[0] + diff[0]), (posf[1] + diff[1]))
        return posp
    return (0, 0)

x, y = find_shovel("SHOVEL")
print(x, y, sep=",")
