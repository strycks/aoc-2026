import sys
from collections import Counter

line = sys.stdin.read().strip()
idx = {c: i for i, c in enumerate("roygbv")}
cnt = Counter(c for c in line)
present = "".join(c for c in "rvbgyo" if c in cnt)
print(sum((idx[c] - idx[p] - 1) % 6 + 1 + (cnt[c] - 1) * 6 for p, c in zip('r' + present, present)))
