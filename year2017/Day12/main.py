
import re
from typing import Dict, List, Set

from python_utils.graph_traversals.connected_components import all_components, reachable

rule = re.compile('(\\d+) <-> ([0-9, ]+)')

edges: Dict[int,List[int]] = {}

groups: List[Set[int]] = []

# parse the input
with open('Day12/input.txt') as f:
    for line in f:
        mat = rule.match(line)
        if mat is None:
            print(f'could not match line {line}')
            exit(1)
        node = int(mat.group(1))
        node_edges = [int(x) for x in mat.group(2).split(', ')]
        edges[node] = node_edges

nodes = set(edges.keys())

# I could have just found the one with zero in it from all components
# but this algorithm is so fast, that it doesn't matter
# this is how someone would have solved part 1 without knowing what was next
component0 = reachable(0,lambda x: iter(edges[x]))
print('Part 1:',len(component0))

components = all_components(nodes,lambda x: iter(edges[x]))
print('Part 2:',len(components))
