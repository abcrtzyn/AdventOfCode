# very cool puzzle
# interesting to see roygbv come back a second time

def valid_single(x: str):
    # determines if a set of characters is allowed to be represented by a single character
    chars = set(x)
    # get rid of the wild card
    chars.discard('?')
    # if there is one or zero of roygbv
    return len(chars) <= 1


def shortest_key(code: str):
    # go through each code, determine the shortest sequence of instructions

    i = 0
    for i in range(1,len(code)+1):
        # for each offset, if all sets of characters are valid, the instruction length is valid
        if all(valid_single(code[j::i]) for j in range(i)):
            return i

    assert False, 'unreachable'

instructions = 0

with open('Day04/input.txt') as f:
    lines = [line.strip() for line in f.readlines()]

for line in lines:
    instructions += shortest_key(line.strip())

print('Part 1:',instructions)

# part 2, just join it up and do it again
# my part 1 solution is quite optimized, no need to make it better

full = ''.join(lines)

print('Part 2:',shortest_key(full))
