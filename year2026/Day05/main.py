# this solution is more efficient to the APL solution because
# it never applies the actions to each number more than once
# the APL solution would run each action on the number 0 every time
# this one tries it once, and stores 0 away to never be processed again

# might be thought as a sort of breadth first search of this interesting graph
# in fact, part 1 is all nodes within 3 steps
# part 2 is find every reachable node on a slightly different graph. To completion


from typing import List, Tuple, cast

with open('Day05/input.txt') as f:
    words = f.readline().strip().split()

actions: List[Tuple[int,int|Tuple[int,int]]] = []

for word in words:
    word = word.strip('[]')
    if word == 'oct':
        actions.append((5,0))
    elif word == 'bksp':
        actions.append((3,10))
    elif word[0] == '*':
        actions.append((2,int(word[1:])))
    elif word[0] == '/':
        actions.append((3,int(word[1:])))
    elif len(word) > 1 and word[1] == '-':
        a, _, b = word.partition('->')
        actions.append((4,(int(a),int(b))))
    else:
        actions.append((1,int(word)))




# (1 A) is append A
# (2 A) is mult A
# (3 A) is divide A
# (4 (A B)) is replace A with B
# (5 0) is oct

def process(number: int, action: int, param: int|Tuple[int,int]):
    match action:
        case 1:
            output = 10*number+cast(int,param)
        case 2:
            output = number*cast(int,param)
        case 3:
            output = number // cast(int,param)
        case 4:
            param = cast(Tuple[int,int],param)
            output = int(str(number).replace(str(param[0]),str(param[1])))
        case 5:
            output = int(f'{number:o}')
        case _:
            raise ValueError('unknown action type, unreachable')
    return output

seen = {0}

queue = [0]
next_queue: List[int] = []

for i in range(3):
    while queue:
        number = queue.pop()
        for action, param in actions:
            output = process(number, action, param)

            if output in seen:
                # we already have this number, it is either seen in a previous iteration, or is in the queue
                # don't need to do anything else with it
                continue
            # print(number,action,output)
            seen.add(output)
            next_queue.append(output)
    queue = next_queue
    next_queue = []

print('Part 1:',sum(seen))

seen = {0}

queue = [0]
next_queue: List[int] = []

new_entries = True

while queue:
    while queue:
        number = queue.pop()
        for action, param in actions:
            output = process(number, action, param)
            if output >= 10000:
                # limiting to 4 digits
                continue

            if output in seen:
                # we already have this number, it is either seen in a previous iteration, or is in the queue
                # don't need to do anything else with it
                continue
            # print(number,action,output)
            seen.add(output)
            next_queue.append(output)
    queue = next_queue
    next_queue = []

print('Part 2:',sum(seen))

