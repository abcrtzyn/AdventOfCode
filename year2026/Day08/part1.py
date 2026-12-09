

with open('Day08/input.txt') as f:
    seed = f.readline().strip().split()[-1]
    start = int(f.readline().strip().split()[-1])
    length = int(f.readline().strip().split()[-1])

word = seed
n = 0

while len(word) < start + length:
    n += 1
    section = word[n-1:n-1+n][::-1]
    word += section

print('Part 1:',word[start-1:start-1+length])


