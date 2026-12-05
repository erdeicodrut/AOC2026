input = [x[1:-1] for x in open("input" if True else "example").read()[:-1].split(" ")]

numbers = {0}


def button_press(x: int, op: str) -> int:
    match op:
        case "bksp":
            return x // 10
        case "oct":
            return int(format(x, "o"))
    if "->" in op:
        [f, t] = op.split("->")
        return int(str(x).replace(f, t))
    if "/" in op:
        return x // int(op[1:])
    if "*" in op:
        return x * int(op[1:])
    else:
        return x * 10 + int(op)


ex_length = 0
for iter in range(2**64):
    current_pass = []
    for x in input:
        for num in numbers:
            a = button_press(num, x)
            if a // 10000 == 0:
                current_pass.append(a)

    numbers.update(current_pass)
    if len(current_pass) == 0 or len(numbers) == ex_length:
        break
    ex_length = len(numbers)

print(sum(numbers))
