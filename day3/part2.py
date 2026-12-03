M = [
    [y == "#" for y in x[:-1]] for x in open("input" if True else "example").readlines()
]

X = len(M)
Y = len(M[0])

squares = set()
for i in range(X - 1):
    for j in range(Y - 1):
        if M[i][j]:
            for x in range(1, min(X - i, Y - j)):
                if M[i + x][j] and M[i][j + x] and M[i + x][j + x]:
                    squares.add(((i, j), (i + x, j), (i, j + x), (i + x, j + x)))

            for dx in range(1, X):
                for dy in range(1, Y):
                    i2 = i + dx
                    j2 = j + dy

                    if i2 + dy >= X or j2 >= Y or j - dx < 0:
                        continue

                    if M[i2][j2] and M[i2 + dy][j2 - dx] and M[i + dy][j - dx]:
                        squares.add(
                            (
                                (i, j),
                                (i2, j2),
                                (i2 + dy, j2 - dx),
                                (i + dy, j - dx),
                            )
                        )


print(len(squares))
