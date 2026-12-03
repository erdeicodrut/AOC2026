M = [[y == '#' for y in x[:-1]] for x in open('input' if False else 'example').readlines()]

X = len(M)
Y = len(M[0])

sum = 0
for i in range(X-1):
    for j in range(Y-1):
        if M[i][j]:
            for x in range(1, min(X-i, Y-j)):
                if M[i+x][j] and M[i][j+x] and M[i+x][j+x]:
                    sum += 1

print(sum)

