from fractions import Fraction
import sys
from collections import defaultdict, deque

pos = {}
info = defaultdict(list)
cons = []

for line in sys.stdin.read().split(sep="\n"):
    if line.strip():
        parts = line.split()
        if parts[2] == 'at':
            pos[parts[0]] = tuple(x for x in map(int, parts[3].split(sep=",")))
        elif parts[2] == 'between':
            u, v, t = parts[0], parts[3], parts[5]
            # u = (v + t) / 2
            # v = 2u - t
            # t = 2u - v
            cons.append((2, u, v, t))
            info[u].append(len(cons) - 1)
            info[v].append(len(cons) - 1)
            info[t].append(len(cons) - 1)
        else:
            u, v = parts[0], parts[4]
            d = tuple(x for x in map(int, parts[2].split(sep=",")))
            # u = v + d
            # v = u - d
            cons.append((1, u, v, d))
            info[u].append(len(cons) - 1)
            info[v].append(len(cons) - 1)

solved = set()
q = deque(pos.keys())
olen = -1
prev = deque()
# start from known facts, go from known facts to solve
# will stop if can't solve anymore
while olen != len(q):
    olen = len(q)
    while q:
        u = q.popleft()
        unsol = False
        for i in info[u]:
            if i not in solved:
                e = cons[i]
                if e[0] == 1:
                    _, x, y, d = e
                    px, py = map(pos.get, e[1:3])
                    if u == x:
                        pos[y] = (px[0] - d[0], px[1] - d[1])
                        q.append(y)
                    else:
                        pos[x] = (py[0] + d[0], py[1] + d[1])
                        q.append(x)
                    solved.add(i)
                else:
                    got = sum(x in pos for x in e[1:])
                    if got == 1:
                        unsol = True
                        continue
                    _, x, y, z = e
                    px, py, pz = map(pos.get, e[1:])
                    if u == x:
                        if y in pos:
                            pos[z] = (2 * px[0] - py[0], 2 * px[1] - py[1])
                            q.append(z)
                        else:
                            pos[y] = (2 * px[0] - pz[0], 2 * px[1] - pz[1])
                            q.append(y)
                    elif u == y:
                        if x in pos:
                            pos[z] = (2 * px[0] - py[0], 2 * px[1] - py[1])
                            q.append(z)
                        else:
                            pos[x] = ((py[0] + pz[0]) // 2, (py[1] + pz[1]) // 2)
                            q.append(x)
                    elif u == z:
                        if x in pos:
                            pos[y] = (2 * px[0] - pz[0], 2 * px[1] - pz[1])
                            q.append(y)
                        else:
                            pos[x] = ((py[0] + pz[0]) // 2, (py[1] + pz[1]) // 2)
                            q.append(x)
                    solved.add(i)
        if unsol:
            prev.append(u)
    prev, q = q, prev

print(len(solved), len(cons), len(pos))

# now, we have to construct a matrix based on unsolved constraints

unk = sorted({p for i in range(len(cons)) if i not in solved
                for p in cons[i][1:4] if isinstance(p, str) and p not in pos})
idx = {v: i for i, v in enumerate(unk)}
A = []
B = []
for i, e in enumerate(cons):
    if i in solved:
        continue
    row, rhs = [0] * len(unk), [0, 0]
    def decide(p, coef): # go to A or B, known -> B, unknown -> A
        if p in idx:
            row[idx[p]] += coef
        else:
            rhs[0] -= coef * pos[p][0]
            rhs[1] -= coef * pos[p][1]
    if e[0] == 1:
        _, u, v, d = e
        decide(u, 1)
        decide(v, -1)
        rhs[0] += d[0]
        rhs[1] += d[1]
    elif e[0] == 2:
        _, u, v, t = e
        decide(u, 2)
        decide(v, -1)
        decide(t, -1)
    A.append(row)
    B.append(rhs)

def gauss(A, B):
   # solve A * X = B
   # A: n * m matrix
   # B: n * k matrix
    n, m, k = len(A), len(A[0]), len(B[0])
    M = [[Fraction(v) for v in A[i]] + [Fraction(v) for v in B[i]] for i in range(n)]
    # M = [A | B]
    where = [-1] * m # pivot row of column
    row = 0
    for col in range(m):
        if row >= n:
            break
        piv = next((r for r in range(row, n) if M[r][col] != 0), None)
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = 1 / M[row][col]
        M[row] = [v * inv for v in M[row]]
        for r in range(n):
            if r != row and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * b for a, b in zip(M[r], M[row])]
        where[col] = row
        row += 1

    # check if there is exactly 1 solution
    ok = all(all(M[r][m + c] == 0 for c in range(k)) for r in range(row, n))

    vals = [None] * m
    for col in range(m):
        r = where[col]
        if r == -1:
            continue
        if all(M[r][c] == 0 for c in range(m) if c != col and where[c] == -1): # be aware of free variable / non pivot var
            vals[col] = M[r][m:]
    return vals, ok

vals, _ = gauss(A, B)
pos.update((unk[k], tuple(v)) for k, v in enumerate(vals) if v is not None)
x, y = pos["X"]
print(x, y, sep=",")
