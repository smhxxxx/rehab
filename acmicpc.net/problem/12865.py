import sys

inputs = sys.stdin.read().splitlines()
n, limit = map(int, inputs.pop(0).split())
bag = []
best = [[0] * (limit+1)]
for i in range(n) :
    stuff = list(map(int, inputs[i].split()))
    bag.append(stuff)
    best.append([0] * (limit+1))

for i, wv in enumerate(bag) :
    seq = i+1
    w = wv[0]
    v = wv[1]

    for lim in range(limit+1) :
        margin = lim - w
        sug = v
        if margin >= 0 :
            sug += best[i][margin]
        else:
            sug = 0

        if sug > best[i][lim] :
            best[seq][lim] = sug
        else:
            best[seq][lim] = best[i][lim]

print(best[n][limit])

