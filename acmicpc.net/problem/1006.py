import sys

# init
inputs = sys.stdin.read().splitLines()
case_cnt = int(inputs.pop(0))

infos = []
inners = []
outers = []

for i, line in enumerate(inputs):
    splited = map(int, line.split())
    linemod = i % 3

    if linemod == 0:
        infos.append(splited)
    elif linemod == 1:
        inners.append(splited)
    else:
        outers.append(splited)


# start
for casenum in range(case_cnt):
    sectors = infos[casenum][0]
    w = infos[casenum][1]
    inner = inners[casenum]
    outer = outers[casenum]
    
    # phase 1
    for cur in range(sectors):
        cur = inner[] 
