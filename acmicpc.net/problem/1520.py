import sys

inputs = sys.stdin.read().splitlines()
y, x = map(int, inputs[0].split())
mapp = []

routes = []
mountains = []
for i in range(y) :
    mapp.append( list(map(int, inputs[1+i].split())) )
    routes.append([0] * x)

for i in range(y):
    for j in range(x):
        hi = mapp[i][j]
        mountains.append( (hi, (i, j)) )

mountains.sort(reverse=True)
routes[0][0] = 1

for peak in mountains :
    hi = peak[0]
    coord = peak[1]
    route = routes[coord[0]][coord[1]]

    if coord[0] > 0 :
        east_hi = mapp[coord[0]-1][coord[1]]
        if east_hi < hi :
            routes[coord[0]-1][coord[1]] += route

    if coord[0] < y-1 :
        west_hi = mapp[coord[0]+1][coord[1]]
        if west_hi < hi :
            routes[coord[0]+1][coord[1]] += route

    if coord[1] < x-1 :
        south_hi = mapp[coord[0]][coord[1]+1]
        if south_hi < hi :
            routes[coord[0]][coord[1]+1] += route

    if coord[1] > 0 :
        north_hi = mapp[coord[0]][coord[1]-1]
        if north_hi < hi :
            routes[coord[0]][coord[1]-1] += route

print(routes[y-1][x-1])
