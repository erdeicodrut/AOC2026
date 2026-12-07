input = [x[:-1] for x in open("input" if True else "example").readlines()]

pos = {}
deltas = {}
betweens = {}

for i in input:
    i = i.split(" is ")
    if i[1].startswith("at "):
        t = i[1][3:].split(",")
        pos[i[0]] = (int(t[0]), int(t[1]))
    elif "from" in i[1]:
        t = i[1].split(" from ")
        te = t[0].split(",")
        deltas[i[0]] = (int(te[0]), int(te[1]), t[1])
    elif "between" in i[1]:
        i[1] = i[1][8:]
        t = i[1].split(" and ")

        betweens[i[0]] = (t[0], t[1])


def find(point: str) -> tuple[int, int]:
    if point in deltas:
        pivot = find(deltas[point][2])
        pos[point] = (pivot[0] + deltas[point][0], pivot[1] + deltas[point][1])
    if point in betweens:
        A = find(betweens[point][0])
        B = find(betweens[point][1])
        pos[point] = ((A[0] + B[0]) // 2, (A[1] + B[1]) // 2)

    return pos[point]


print(find("SHOVEL"))
