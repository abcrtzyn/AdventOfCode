# something about sum of divisors
# brute force approach is not fast enough. Lets try this



# First thing, is just divide the input number by 10 for part 1 and 11 for part 2
with open('Day20/input.txt') as f:
    key = int(f.read())

goal_1 = (key-1) // 10 + 1
goal_2 = (key-1) // 11 + 1

houses = [1]*(goal_1+1) # goal 1 is a very generous upper bound

elf = 0
for elf in range(2,goal_1):
    for i in range(elf, goal_1, elf):
        houses[i] += elf
    
    if houses[elf] >= goal_1:
        break

print('Part 1:',elf)

houses = [1]*(goal_2+1) # goal 1 is a very generous upper bound

elf = 0
for elf in range(2,goal_2):
    for i in range(elf, 50, elf):
        if i >= len(houses):
            break
        houses[i] += elf
    
    if houses[elf] >= goal_2:
        break

print('Part 2:',elf)
