import sys
from collections import Counter

#   ..#..
#   .....#
#   .....
#   .#...
#   ....#

#   ..#...#
#   .....
#   .....
#   .....
#   ..#...#

#   ..#..
#   .....
#   #...#
#   .....
#   ..#..
#
# (i, j) - (i + rot, j + k - rot) - (i + k - rot, j - rot) - (i + k, j + k - 2 * rot)
a = sys.stdin.read().split()
ans = 0
pts = Counter((i, j) for i in range(len(a)) for j in range(len(a[0])) if a[i][j] == '#')
for i, j in pts:
    for k in range(1, max(len(a), len(a[0]))):
        for rot in range(k):
            if pts[(i + rot, j + k -rot)] and pts[(i + k - rot, j - rot)] and pts[(i + k, j + k - 2 * rot)]:
                ans += 1
print(ans)
