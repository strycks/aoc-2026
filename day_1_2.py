import sys
from collections import Counter
from math import prod

cnt = Counter(map(int, sys.stdin.read().split()))
print(prod(k for k, _ in cnt.most_common()[-3:]))
