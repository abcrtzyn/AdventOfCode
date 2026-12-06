# I'm seeing just brute force this thing.
# just make a grid, make the grid resize if it needs to

# I think it is just pick a number, get every number connected
# then it is a matter of finding which number connects to both X and Y to fill the grid
# I'm assuming each edge is given at least once
# So maybe we can find a corner (only two edges) and work from there

TEST = False
if TEST:
    print('TEST DATA ACTIVE')

# Step 1
# parse and understand the edges

from collections import defaultdict
from typing import Dict, List, Set, Tuple

import numpy as np
import sympy as sp

edges: Dict[int,Set[int]] = defaultdict(set)

with open('Day06/test_input.txt' if TEST else 'Day06/input.txt') as f:
    for line in f:
        astr, bsstr = line.strip().split('-')
        a = int(astr)
        bs = [int(x) for x in bsstr.split(',')]
        for b in bs:
            edges[a].add(b)
            edges[b].add(a)


corner = None
for n in edges:
    if len(edges[n]) == 2:
        corner = n
        break

if corner is None:
    print('could not find a corner somehow?')
    exit(1)

row1: List[int] = [corner]
row2: List[int] = []


n3 = edges[corner].pop()
edges[n3].discard(corner)
row2.append(n3)

current_r1 = corner
current_r2 = n3
while True:
    previous_r1 = current_r1
    previous_r2 = current_r2
    # pick the next element in the row
    if len(edges[previous_r1]) == 0:
        break
    current_r1 = edges[previous_r1].pop()
    edges[current_r1].discard(previous_r1)
    row1.append(current_r1)

    # we have
    # previous_r1 -- current_r1
    # |              |
    # previous_r2 -- ?
    # now we fill in what connects


    current_r2 = edges[current_r1].intersection(edges[previous_r2]).pop()
    edges[current_r2].discard(current_r1)
    edges[current_r2].discard(previous_r2)
    edges[current_r1].discard(current_r2)
    edges[previous_r2].discard(current_r2)
    row2.append(current_r2)

# actually it is really easy from here
grid: List[List[int]] = []

grid.append(row1)
grid.append(row2)

while True:
    rowp = grid[-1]
    if len(edges[rowp[0]]) == 0:
        break
    # the row is just the last edge in the set for each of these nodes
    rowx = [edges[n].pop() for n in rowp]
    # then we clear out all the rest of the edges of the row we just made to make it work again.
    for i in range(len(rowx)):
        edges[rowx[i]].discard(rowp[i])
        if i != 0:
            edges[rowx[i]].discard(rowx[i-1])
        if i != len(rowx)-1:
            edges[rowx[i]].discard(rowx[i+1])

    grid.append(rowx)

# now to find the middle
ci = len(grid)//2
print('Part 1:',grid[ci][ci])

# and where is 2026 compared to 1, 2, and 3
# 1, 2, and 3 define a plane
# I smell fancy matrix math
# this is change of basis on a common basis
# the common basis is just known
# I'm considering point 1 to be the origin. All shifts will be from that.
# va2 = pa2-pa1 in grid space
# va3 = pa3-pa1 in grid space
# Ma = (va2,va3)  this converts A space to common

# vb2 = pb2-pb1 in new space
# vb3 = pb3-pb1 in new space
# Mb = (vb2,vb3)  this converts B space to common, inverse converts common to B


# given a point pax in grid space
# pbx = p1b + Mb^-1 * Ma * (pax - pa1)

def index_of(grid: List[List[int]],target: int) -> Tuple[int,int]:
    # did not feel like implementing this myself today, internet code for this
    return next(((r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == target))



# lets get the basis coords in grid spcae, I'm applying the shift already here
pa1 = np.array(index_of(grid,1))
pa2 = np.array(index_of(grid,2)) - pa1
pa3 = np.array(index_of(grid,3)) - pa1
pa2026 = np.array(index_of(grid,7 if TEST else 2026)) - pa1

if TEST:
    pb1 = np.array((11,20))
    pb2 = np.array((10,22)) - pb1
    pb3 = np.array((12,20)) - pb1
else:
    pb1 = np.array((47,30))
    pb2 = np.array((29,59)) - pb1
    pb3 = np.array((56,35)) - pb1

ma = sp.Matrix((pa2,pa3))
mb = sp.Matrix((pb2,pb3))

# this computes mb^-1 * ma precisely.
m_a_to_b = mb.LUsolve(ma) # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

pb2026 = pb1 + m_a_to_b @ pa2026 # pyright: ignore[reportUnknownVariableType]

print('Part 2:',f'{pb2026[0]},{pb2026[1]}')
