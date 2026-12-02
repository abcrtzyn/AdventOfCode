
from itertools import product
from typing import Tuple

from python_utils.graph_traversals.connected_components import count_components
from year2017.Day10.main import knothash

with open('Day14/input.txt') as f:
    KEY = f.readline().strip()


def get_grid(key: str):
    for i in range(128):
        yield knothash(bytes(key + '-' + str(i),'ascii'))


grid = list(int.from_bytes(x) for x in get_grid(KEY))

count = 0

for row in grid:
    count += row.bit_count()
        
print('Part 1:',count)

# # print the grid if you want
# for line in grid:
#     print(f'{line:0128b}')
# exit()

def is_used(x:int,y:int):
    # is this coordinate a 1 in the bit
    r = grid[x]
    # bit mask time
    # 0 is most significant, 127 is least significant
    c = r & (1 << (127-y))
    
    return c != 0


def neighbor(node: Tuple[int,int]):
    for xof,yof in [(0,1),(0,-1),(1,0),(-1,0)]:
        neighbor = (node[0]+xof,node[1]+yof)
        if neighbor[0] < 0 or neighbor[1] < 0 or neighbor[0] >= 128 or neighbor[1] >= 128:
            continue
        if not is_used(neighbor[0],neighbor[1]):
            continue
        # is a neighbor if it is on the grid and it is used
        yield neighbor

# get all cells that are actually used cells
all_nodes = filter(lambda a: is_used(*a),product(range(128),range(128)))

# using the set of all nodes, get the list of connected components
components = count_components(set(all_nodes),neighbor)

print('Part 2:',components)
