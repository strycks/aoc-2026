import sys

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
n, m = len(a), len(a[0])
pts = {(i, j) for i in range(n) for j in range(m) if a[i][j] == '#'}
ans = sum(1 for i, j in pts for k in range(1, n - i) for rot in range(k)
            if (i + rot, j + k -rot) in pts
            and (i + k - rot, j - rot) in pts
            and (i + k, j + k - 2 * rot) in pts)
print(ans)
