import sys

line = sys.stdin.read().strip()
idx = {c: i for i, c in enumerate("roygbv")}
print(sum((idx[c] - idx[p] - 1) % 6 + 1 for p, c in zip("r" + line, line)))
