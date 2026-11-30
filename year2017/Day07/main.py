# part 1, find the root of the tree

# I think just pick a node, and trace it back


import re
from typing import Dict, List, Tuple

line_rule = re.compile(r'(\w+) \((\d+)\)( -> (.*))?')

weights: Dict[str,int] = {}
children: Dict[str,List[str]] = {}
parents: Dict[str,str] = {}

with open('Day07/input.txt') as f:
    for line in f:
        mat = line_rule.match(line.strip())
        if mat is None:
            print(f'the rule could not match "{line.strip()}"')
            exit(1)
        name, weight, _, children_string = mat.groups()
        weights[name] = int(weight)
        if children_string is not None:
            children_list = children_string.split(', ')
            children[name] = children_list
            for child in children_list:
                parents[child] = name

# traverse the tree up from any node.
node = list(weights.keys())[0]
while node in parents:
    node = parents[node]

root = node
print('Part 1:',root)


def find_odd_one_out(items: List[int]):
    # Fewer than 3 elements cannot have a single majority element
    
    if len(items) == 0 or len(items) == 1:
        return None
    if len(items) == 2:
        if items[0] == items[1]:
            return None
        raise ValueError(f'unsure of what to do with 2 element list with two different values. {items}')

    # Identify the majority value from the first 3 elements
    if items[0] == items[1] or items[0] == items[2]:
        common = items[0]
    elif items[1] == items[2]:
        common = items[1]
    else:
        # All first 3 elements are different (more than one odd element)
        raise ValueError('more than 2 different elements in the first 3 elements')

    # Find the single element that differs from the majority
    for i, val in enumerate(items):
        if val != common:
            return i, val

    return None


def is_balanced(node:str) -> Tuple[bool,int]:
    # its a silly function.
    # as it is working, the return value is True and the weight of the tree
    # if it finds an error, the return value is False and the corrected weight of the node that needs to be corrected


    # get the weights of all the sub towers
    sub_weights: List[int] = []
    if node in children:
        for s in children[node]:
            res, weight = is_balanced(s)
            if res is False:
                return False, weight
            sub_weights.append(weight)

    res = find_odd_one_out(sub_weights)
    if res is not None:
        # discrepency
        index, weight = res
        common = sub_weights[index-1] # this will always be valid and not be the discrepency weight
        difference = weight - common
        target_node = children[node][index]
        target_weight = weights[target_node]
        required_weight = target_weight-difference
        return False, required_weight

    return True, weights[node] + sum(sub_weights)
    

print('Part 2:', is_balanced(root)[1])



