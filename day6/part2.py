input = [x[:-1].split("-") for x in open("input" if True else "example").readlines()]

from collections import defaultdict
from os.path import abspath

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

for step in range(8):
    coords = []
    to_find = (0, 0)
    for i in range(grid_size):
        for j in range(grid_size):
            if grid[i][j] == 1:
                coords.append(((i, j), (47, 30)))
            if grid[i][j] == 2:
                coords.append(((i, j), (29, 59)))
            if grid[i][j] == 3:
                coords.append(((i, j), (56, 35)))
            if grid[i][j] == 2026:
                to_find = (i, j)

    if (
        coords[0][0][0] - coords[0][1][0]
        == coords[1][0][0] - coords[1][1][0]
        == coords[2][0][0] - coords[2][1][0]
        and coords[0][0][1] - coords[0][1][1]
        == coords[1][0][1] - coords[1][1][1]
        == coords[2][0][1] - coords[2][1][1]
    ):
        dx = coords[0][0][0] - coords[0][1][0]
        dy = coords[0][0][1] - coords[0][1][1]

        x, y = to_find[0] - dx, to_find[1] - dy
        print(x, y)
        break

    grid = [list(row) for row in zip(*grid[::-1])]
    if step == 3:
        grid = grid[::-1]
