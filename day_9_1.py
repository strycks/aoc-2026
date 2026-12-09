import sys

grid = [[c for c in line] for line in sys.stdin.read().split() if line.strip()]
dx, dy = [-1, 1, 0, 0], [0, 0, -1, 1]
n, m = len(grid), len(grid[0])

def try_fill(x, y):
    if grid[x][y] != '.':
        return

    def valid(x, n):
        return x < n and x >= 0

    blsides = [(x + dx[i], y + dy[i]) for i in range(4)
                if valid(x + dx[i], n) and valid(y + dy[i], m) and grid[x + dx[i]][y + dy[i]] == '.']
    ocsides = [(x + dx[i], y + dy[i]) for i in range(4)
                if valid(x + dx[i], n) and valid(y + dy[i], m) and grid[x + dx[i]][y + dy[i]] not in {'.', '#'}]

    def connect(x, y, i, j):
        if grid[i][j] == '-':
            return (y == j - 1 or y == j + 1) and x == i
        if grid[i][j] == '|':
            return (x == i + 1 or x == i - 1) and y == j
        if grid[i][j] == 'L':
            return (y == j + 1 and x == i) or (y == j and x == i - 1)
        if grid[i][j] == '7':
            return (y == j and x == i + 1) or (y == j - 1 and x == i)
        if grid[i][j] == 'J':
            return (y == j - 1 and x == i) or (y == j and x == i - 1)
        if grid[i][j] == 'F':
            return (y == j + 1 and x == i) or (y == j and x == i + 1)

    def decide(x, y, i, j):
        if grid[i][j] == '.':
            if x == i - 1:
                return 'u'
            elif x == i + 1:
                return 'd'
            elif y == j - 1:
                return 'r'
            elif y == j + 1:
                return 'l'
        if grid[i][j] == '-':
            if y == j - 1:
                return 'r'
            elif y == j + 1:
                return 'l'
        if grid[i][j] == '|':
            if x == i - 1:
                return 'u'
            elif x == i + 1:
                return 'd'
        if grid[i][j] == 'L':
            if x == i - 1:
                return 'u'
            else:
                return 'l'
        if grid[i][j] == '7':
            if y == j - 1:
                return 'r'
            else:
                return 'd'
        if grid[i][j] == 'J':
            if x == i - 1:
                return 'u'
            else:
                return 'r'
        if grid[i][j] == 'F':
            if x == i + 1:
                return 'd'
            else:
                return 'l'

    def get_char(allowed_dir):
        if len(allowed_dir) <= 1 or len(allowed_dir) >= 3:
            return '#'
        if allowed_dir == {'l', 'r'}:
            return '-'
        if allowed_dir == {'u', 'd'}:
            return '|'
        if allowed_dir == {'l', 'u'}:
            return '7'
        if allowed_dir == {'r', 'u'}:
            return 'F'
        if allowed_dir == {'l', 'd'}:
            return 'J'
        if allowed_dir == {'r', 'd'}:
            return 'L'


    def fill(x, y, connects):
        forced = set()
        s = set()
        for i, j in connects:
            if grid[i][j] == '.':
                s.add(decide(x, y, i, j))
            else:
                forced.add(decide(x, y, i, j))
        return forced, s

    connects = [(u, v) for u, v in ocsides if connect(x, y, u, v)]
    connects += [(u, v) for u, v in blsides]
    # . x .
    # x * x
    # . x .
    forced_dir, possible_dir = fill(x, y, connects)
    if len(forced_dir) <= 1:
        forced_dir |= possible_dir
    tmp = get_char(forced_dir)
    if tmp != '#':
        grid[x][y] = tmp
    return

def fill_grid():
    for i in range(n):
        for j in range(m):
            try_fill(i, j)


prevcnt = 0
nowcnt = sum(1 for line in grid for c in line if c not in {'.', '#'})

while prevcnt != nowcnt:
    prevcnt = sum(1 for line in grid for c in line if c not in {'.', '#'})
    fill_grid()
    nowcnt = sum(1 for line in grid for c in line if c not in {'.', '#'})
#    for i in range(n):
#        print("".join(grid[i]))
#    print("*********")

base_cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
tot = 0
for i in range(n):
    for j in range(m):
        if grid[i][j] not in {'.', '#'}:
            tot += base_cost[grid[i][j]] * (1 + i + j * 1000)
print(tot)
