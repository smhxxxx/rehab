import sys

# init
inputs = sys.stdin.read().splitlines()
players_cnt = int(inputs[0])
team1_scores = list(map(int, inputs[1].split()))
team2_scores = list(map(int, inputs[2].split()))

# calc combinations
fullmask = (1 << players_cnt) - 1
mask = fullmask >> (players_cnt // 2)
limit = fullmask - mask

def mask_next(mask):
    lowest = -mask & mask
    temp = mask + lowest
    changed = temp ^ mask
    appendings = (changed // lowest) >> 2
    return temp + appendings

def printmask(mask):
    ptr = 1 << (players_cnt - 1)
    maskarr = []
    while ptr > 0:
        maskarr.append(mask & ptr)
        ptr >>= 1
    print(maskarr)


diffmin = -1
diffmin_mask = mask

while mask <= limit:
    team1 = []
    team2 = []

    ptr = 1 << (players_cnt-1)
    i = 0
    while ptr > 0:
        if mask & ptr > 0:
            team1.append(team1_scores[i])
        else:
            team2.append(team2_scores[i])
        ptr >>= 1
        i += 1

    diff = sum(team1) - sum(team2)

    if abs(diff) < diffmin or diffmin < 0:
        diffmin = abs(diff)
        diffmin_mask = mask
    elif abs(diff) == diffmin:
        if mask > diffmin_mask:
            diffmin_mask = mask

    #printmask(mask)
    mask = mask_next(mask)


# print
teams = []
ptr = 1 << (players_cnt - 1)
while ptr > 0:
    if ptr & diffmin_mask > 0:
        teams.append(1)
    else:
        teams.append(2)
    ptr >>= 1

print(*teams)


