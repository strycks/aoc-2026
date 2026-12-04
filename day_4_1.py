import sys

#    o??v???y
#    1  4   8
# k5 1 34 6 8

def minlen(line):
    n = len(line)
    for k in range(1, n + 1):
        if all(len(set(line[i::k]) - {'?'}) <= 1 for i in range(k)):
            return k
    return n

print(sum(minlen(line) for line in sys.stdin.read().split()))
