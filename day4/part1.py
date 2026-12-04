input = [x[:-1] for x in open("input" if True else "example").readlines()]


def find_pattern(bar: str) -> int:
    for pattern_size in range(1, len(bar) + 1):
        pattern = ["?"] * pattern_size
        found = True

        for i in range(len(bar)):
            if bar[i] != "?":
                if pattern[i % len(pattern)] == "?":
                    pattern[i % len(pattern)] = bar[i]
                elif pattern[i % len(pattern)] == bar[i]:
                    continue
                else:
                    found = False
                    break

        if found:
            return pattern_size
    return 0


s = sum([find_pattern(bar) for bar in input])

print(s)
