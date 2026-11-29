from typing import Dict, Tuple


with open('Day25/input.txt') as f:
    current = f.readline()[-3]
    iterations = int(f.readline().split()[5])
    f.readline()
    states: Dict[str,Tuple[Tuple[int,str,str],Tuple[int,str,str]]] = {}
    
    while line := f.readline():
        state = line[-3]
        f.readline()
        zero_write = int(f.readline()[-3])
        zero_move = 'r' if f.readline().split()[-1] == 'right.' else 'l'
        zero_next_state = f.readline()[-3]
        f.readline()
        one_write = int(f.readline()[-3])
        one_move = 'r' if f.readline().split()[-1] == 'right.' else 'l'
        one_next_state = f.readline()[-3]
        f.readline()
        states[state] = ((zero_write,zero_move,zero_next_state),(one_write,one_move,one_next_state))

tape = [0]
pos = 0


for _ in range(iterations):
    write, direction, next_state = states[current][tape[pos]]
    tape[pos] = write
    current = next_state
    # move
    if direction == 'l':
        if pos == 0:
            # shift the tape
            tape.insert(0,0)
        else:
            pos -= 1
    else:
        if pos == len(tape)-1:
            tape.append(0)
        pos += 1

print('Part 1:',tape.count(1))
