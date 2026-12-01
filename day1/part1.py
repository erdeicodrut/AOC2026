input = [int(x) for x in  open('realinput').read().split('\n')[:-1]]

from collections import defaultdict
freq = defaultdict(int)

for i in input: 
    freq[i]+=1

freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

p = 1
for i in freq[0:3]:
    p *= i[0] 

print(p)
