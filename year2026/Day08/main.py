
from math import isqrt


with open('Day08/input.txt') as f:
    seed = f.readline().strip().split()[-1]
    start = int(f.readline().strip().split()[-1])
    length = int(f.readline().strip().split()[-1])

seed_length = len(seed)

# we need to figure out what index of the seed occurs at ...
# we need to iterate the indicies. So index 100000 maps to 6000 and 6000 maps to 300 until we get to the seed indicies
# and here it is, really happy with it
# it involves the inverse function of triangular numbers, which is fun
def previous_index(i: int):
    looking = i-seed_length
    # section = int(sqrt(2*looking-2+1/4)+1/2)
    # first_in_section = int(1/2*section**2-1/2*section+1)
    # return first_in_section+2*section-looking-1
    
    # return int(0.5*(floor(sqrt(2*looking+0.25-2)+0.5)+1.5)**2-9/8-looking)
    
    return int(0.5*((isqrt(8*looking-7)+1)//2+1.5)**2-9/8-looking)
    


result = ''

for i in range(start,start+length):
    j = i
    while j > seed_length:
        j = previous_index(j)
    result += seed[j-1]

print('Part 1:',result)


start += 100_000_000_000_000
result = ''

for i in range(start,start+length):
    j = i
    while j > seed_length:
        j = previous_index(j)
    result += seed[j-1]

print('Part 2:',result)
