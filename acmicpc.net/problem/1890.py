import sys

inputs = sys.stdin.read().splitlines()
size = int(inputs[0])

board = []
suc_map = []
for i in range(size) :
    nextline = list(map(int, inputs[i+1].split()))
    board.append(nextline)
    suc_line = [-1] * size
    suc_map.append(suc_line)

def search(pos) :
    if size <= pos[0] or size <= pos[1]:
        return 0
    if size-1 == pos[0] and size-1 == pos[1]:
        return 1

    stepsize = board[pos[0]][pos[1]]
    if stepsize == 0 :
        return 0
    if suc_map[pos[0]][pos[1]] != -1 :
        return suc_map[pos[0]][pos[1]]
    
    right = (pos[0]+stepsize, pos[1])
    down = (pos[0], pos[1]+stepsize)
    suc = search(right) + search(down)
    
    suc_map[pos[0]][pos[1]] = suc
    return suc

print(search((0, 0)))

