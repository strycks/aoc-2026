import sys

seed = []
st = 0
sz = 0
for line in sys.stdin.read().split(sep='\n'):
    if line.strip():
        words = line.split()
        if words[0] == "Seed:":
            seed = [c for c in words[1]]
        elif words[1] == "start:":
            st = int(words[2])
        else:
            sz = int(words[2])

cur = 1
while len(seed) < st + sz - 1:
    rev = seed[cur - 1:2 * cur - 1]
    rev.reverse()
    seed += rev
    cur += 1

print("".join(seed[st - 1:st + sz - 1]))
