input = [x[:-1].split("-") for x in open("input" if True else "example").readlines()]

from collections import defaultdict

connections = defaultdict(set)

for x, y in input:
    for i in y.split(","):
        connections[int(x)].add(int(i))
        connections[int(i)].add(int(x))

lengths = [(len(y), x) for x, y in connections.items()]
lengths.sort()

threes = [x for x in lengths if x[0] == 3]
grid_size = len(threes) // 4 + 2
grid = [[0] * grid_size for _ in range(grid_size)]

connections = {x: list(y) for x, y in connections.items()}

for x, y in connections.items():
    y = y.sort(key=lambda x: len(connections[x]))

grid[0][0] = lengths[0][1]

placed = [x for row in grid for x in row if x != 0]

for i in range(1, len(grid)):
    to_place = [x for x in connections[grid[i - 1][0]] if x not in placed]
    grid[i][0] = to_place[0]
    placed.append(to_place[0])

for j in range(1, len(grid)):
    for i in range(len(grid)):
        to_place = [x for x in connections[grid[i][j - 1]] if x not in placed]
        grid[i][j] = to_place[0]
        placed.append(to_place[0])

print(grid[grid_size // 2][grid_size // 2])
