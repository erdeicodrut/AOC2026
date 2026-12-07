from sympy import Symbol, linsolve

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


def solve_dimension(dimension: int):
    variables = {}

    def get(key):
        if key in pos:
            return pos[key][dimension]

        if key not in variables:
            variables[key] = Symbol(key)

        return variables[key]

    equations = []

    for key, v in deltas.items():
        for dx, dy, pivot in v:
            equations.append(get(key) - get(pivot) - (dx, dy)[dimension])

    for key, v in betweens.items():
        for start, end in v:
            equations.append(2 * get(key) - get(start) - get(end))

    if not variables:
        return {}

    result = linsolve(equations, list(variables.values()))

    if not result:
        raise ValueError("Inconsistent constraints")

    return dict(zip(variables.keys(), next(iter(result))))


xs = solve_dimension(0)
ys = solve_dimension(1)

for key in xs.keys() & ys.keys():
    if xs[key].is_number and ys[key].is_number:
        pos[key] = (xs[key], ys[key])

print(len(pos))
print(pos["X"])
