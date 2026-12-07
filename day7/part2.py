input = open("input").read().splitlines()

type Position = tuple[int, int]
type Delta = tuple[int, int, str]
type Between = tuple[str, str]

from collections import defaultdict

pos: defaultdict[str, Position] = defaultdict()
deltas: defaultdict[str, list[Delta]] = defaultdict(list)
betweens: defaultdict[str, list[Between]] = defaultdict(list)

for i in input:
    i = i.split(" is ")
    if i[1].startswith("at "):  # positioning
        t = i[1][3:].split(",")
        pos[i[0]] = (int(t[0]), int(t[1]))
    elif "from" in i[1]:
        t = i[1].split(" from ")  # delta
        te = t[0].split(",")
        deltas[i[0]].append((int(te[0]), int(te[1]), t[1]))
    elif "between" in i[1]:  # between
        i[1] = i[1][8:]
        t = i[1].split(" and ")

        betweens[i[0]].append((t[0], t[1]))

print(len(input))

changed = True
while changed:
    changed = False

    for key, v in deltas.items():
        for a, b, pivot in v:
            if key not in pos and pivot in pos:
                pos[key] = (pos[pivot][0] + a, pos[pivot][1] + b)
                changed = True
            if key in pos and pivot not in pos:
                pos[pivot] = (pos[key][0] - a, pos[key][1] - b)
                changed = True

    for key, v in betweens.items():
        for start, end in v:
            if key not in pos and start in pos and end in pos:
                pos[key] = (
                    (pos[start][0] + pos[end][0]) // 2,
                    (pos[start][1] + pos[end][1]) // 2,
                )
                changed = True

            if key in pos and start not in pos and end in pos:
                pos[start] = (
                    2 * pos[key][0] - pos[end][0],
                    2 * pos[key][1] - pos[end][1],
                )
                changed = True

            if key in pos and start in pos and end not in pos:
                pos[end] = (
                    2 * pos[key][0] - pos[start][0],
                    2 * pos[key][1] - pos[start][1],
                )
                changed = True


print(len(pos))
print(pos["CP"])
