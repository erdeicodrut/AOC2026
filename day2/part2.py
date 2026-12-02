input = 'r'+ open('input').read()[:-1]

pattern = 'roygbv'
map = pattern*3

import itertools
from os import read
pairs = [ x for x in itertools.product(pattern,pattern) ]

distances = {
    (x, y): map[map.find(x)+1:].find(y)+1
    for x, y in pairs
}

longest = { x: sorted({(y, distances[(x, y)]) for y in pattern}, key=lambda x : x[1], reverse=True) for x in pattern }

freq = {x: input[1:].count(x) for x in input[1:]}
print(freq)
for x in pattern:
    freq.setdefault(x, 0)

out = 'r'

for i in range(len(input)-1):
    curr = out[-1]

    match = next(x for x, y in longest[curr] if freq[x] > 0)
    print(match)

    out+=match
    print(out)
    freq[match]-=1
    print(freq)

print( 
    sum(
        [distances[x] for x in itertools.pairwise(out)]
    )
)

