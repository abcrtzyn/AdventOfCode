#  this is the same as a 2016 day 21
# except that we have to parse chars and not lines

from io import TextIOWrapper
from typing import Dict, List, Literal, Tuple

def swap_pos(word: List[str], x: int,y: int):    
    temp = word[x]
    word[x] = word[y]
    word[y] = temp
    
    return word

def swap_ltr(word: List[str],x: str, y: str):
    i = word.index(x)
    j = word.index(y)
    
    temp = word[i]
    word[i] = word[j]
    word[j] = temp
    
    return word

def rotate_dir(word: List[str], steps: int):

    if True:
        # rotate right
        newword = word[-steps:] + word[0:-steps]
    else:
        # rotate left
        newword = word[steps:] + word[:steps]

    return newword


def read_until_char(f:TextIOWrapper, term: str):
    s = ''
    c = f.read(1)
    while c != term and c != '\n':
        s += c
        c = f.read(1)
    return s

instructions: List[Tuple[Literal['s'],int]|Tuple[Literal['x'],int,int]|Tuple[Literal['p'],str,str]] = []

with open('Day16/input.txt') as f:
    while True:
        match f.read(1):
            case 's':
                shift = int(read_until_char(f,','))
                instructions.append(('s',shift))
                # word = rotate_dir(word,shift)
            case 'x':
                a = int(read_until_char(f,'/'))
                b = int(read_until_char(f,','))
                instructions.append(('x',a,b))
                # word = swap_pos(word,a,b)
            case 'p':
                a = read_until_char(f,'/')
                b = read_until_char(f,',')
                instructions.append(('p',a,b))
                # word = swap_ltr(word,a,b)
            case '':
                break
            case _:
                print('no idea what char this is')
                exit(1)

def dance(word: List[str]) -> List[str]:
    for instruction in instructions:
        match instruction[0]:
            case 's':
                word = rotate_dir(word,instruction[1])
            case 'x':
                word = swap_pos(word,instruction[1],instruction[2])
            case 'p':
                word = swap_ltr(word,instruction[1],instruction[2])
            case _:
                assert False, 'unreachable'
    return word


string = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p']

string = dance(string)
print('Part 1:',''.join(string))

# I have learned that the algorithm follows a loop.
# we can count how many iterations it takes to complete the loop
# I had previously checked until the same sequence came up
# some match about shuffles means that is not necessary
initial_string = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p']

states: Dict[int,str] = {}
iterations = 1 # just using the first iteration from part 1
states[iterations] = ''.join(string)
while string != initial_string:
    string = dance(string)
    iterations += 1
    states[iterations] = ''.join(string)

print('Part 2:',states[1_000_000_000 % iterations])
