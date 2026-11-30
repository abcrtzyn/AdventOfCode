



from collections import defaultdict
from math import lcm
import re
from typing import Dict, List, Set, Tuple
rule = re.compile('(\\d+): (\\d+)')

cameras: List[Tuple[int,int]] = []
# parse each line first
with open('Day13/input.txt') as f:
    for line in f:
        lstr,rstr = line.split(': ')

        l = int(lstr)
        r = 2*int(rstr)-2  # the *2 -2 accounts for the oscilating behavior.
        cameras.append((l%r,r))

# for every modulus key, t % key must not be in value
negative_modsets: Dict[int,Set[int]] = defaultdict(set)

for l,r in cameras:
    negative_modsets[r].add(l)

for k1 in sorted(negative_modsets.keys()):
    for k2 in sorted(negative_modsets.keys()):
        if k1 == k2:
            break
        if k1 % k2 != 0:
            # k2 is not a factor
            continue
        # k2 is a factor
        n = k1 // k2
        s = negative_modsets[k2]
        for v in s:
            for i in range(n):
                negative_modsets[k1].add(v + k2 * i)

positive_modsets: Dict[int,Set[int]] = defaultdict(set)

for k,v in negative_modsets.items():
    for i in range(k):
        if i not in v:
            positive_modsets[k].add(i)

# for k in sorted(positive_modsets.keys()):
#     print(k,list(sorted(positive_modsets[k])))

# a valid t is one where key - t % key is in value for all items in postive_modsets
# find all the ones that are length 1 (most of them), multiply them all up
singles = {k:v for k,v in positive_modsets.items() if len(v) == 1}
the_rest = {k:v for k,v in positive_modsets.items() if len(v) != 1}

# just straight up take this code from 2016 day 15
mult = 1
t = 0
for mod, poss in singles.items():
    # add on the multiplier until the desired mod is reached
    pos = poss.pop()
    while (t + pos) % mod != 0:
        t += mult
    
    # add that discs frequency to the multiplier
    mult = lcm(mult,mod)


while True:
    for k,v in the_rest.items():
        if (-t) % k not in v:
            break
    else:
        # all were valid
        break
    
    t += mult


print('Part 2:',t)
