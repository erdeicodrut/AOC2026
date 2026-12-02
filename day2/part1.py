input = 'r'+ open('input').read()[:-1]

map = 'roygbv'*3

import itertools
from os import read
pairs = [ x for x in itertools.product(map,map) ]

distances = {
    (x, y): map[map.find(x)+1:].find(y)+1
    for x, y in pairs
}

print( 
    sum(
        [distances[x] for x in itertools.pairwise(input)]
    )
)

