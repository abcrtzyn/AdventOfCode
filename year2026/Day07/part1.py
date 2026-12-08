# I like this problem.
# many advent of code puzzles have done stuff like this

from collections import defaultdict
import re
from typing import Dict, List, Literal, Tuple

# step 1, parsing
loc_rule = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
off_rule = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
bet_rule = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
rules = [('loc',loc_rule), ('off',off_rule), ('bet',bet_rule)]

# Loc_Type = Tuple[Literal['loc'],Tuple[int,int]]
Off_Type = Tuple[Literal['off'],Tuple[str,Tuple[int,int]]]
Bet_Type = Tuple[Literal['bet'],Tuple[str,str]]
Inst_Type = Off_Type | Bet_Type

instructions: Dict[str,List[Inst_Type]] = defaultdict(list)
coords: Dict[str,Tuple[int,int]] = {}

def match_string(s: str) -> Tuple[str,re.Match[str]] | Tuple[None,None]:
    for typ, pat in rules:
        mat = pat.match(s)
        if mat is not None:
            return typ,mat
    return None, None


with open('Day07/input.txt') as f:
    for line in f:
        res = match_string(line)
        if res[0] is None:
            print(f'could not parse line "{line}"')
            exit(1)
        typ, mat = res
        match typ:
            case 'loc':
                point, xstr, ystr = mat.groups()
                coords[point] = (int(xstr),int(ystr))
            case 'off':
                point, xstr, ystr, fromm = mat.groups()
                instructions[point].append(('off',(fromm,(int(xstr), int(ystr)))))
            case 'bet':
                point, pa, pb = mat.groups()
                instructions[point].append(('bet',(pa,pb)))
            case _:
                raise ValueError('unreachable')

# now the instrcutions are parsed, to find the shovel
# step 2, evaluate

def add_tuples(a: Tuple[int,int], b: Tuple[int,int]):
    return (a[0]+b[0],a[1]+b[1])

def average_tuples(a: Tuple[int,int], b: Tuple[int,int]):
    x,y = add_tuples(a,b)
    if x % 2 != 0 or y % 2 != 0:
        raise ValueError('non-integer values incoming')
    return (x//2,y//2)

# recursively evalutate points
def evaluate(point: str) -> Tuple[int,int]:
    if point in coords:
        return coords[point]
    inst = instructions[point][-1] # just pick the last instruction, doesn't matter
    match inst[0]:
        case 'off':
            params = inst[1]
            c = add_tuples(evaluate(params[0]),params[1])
            coords[point] = c
            return c
        case 'bet':
            params = inst[1]
            pa = evaluate(params[0])
            pb = evaluate(params[1])
            c = average_tuples(pa,pb)
            coords[point] = c
            return c

        case _:
            raise ValueError('unreachable')

c = evaluate('SHOVEL')
print('Part 1:',f'{c[0]},{c[1]}')


# x = evaluate('X')
# print('Part 2:',f'{x[0]},{x[1]}')

