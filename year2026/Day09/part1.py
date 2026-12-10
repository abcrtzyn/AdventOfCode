# interesting. I going to guess that part 2 is actually finish the board somehow, maybe minimum time (which would be quite hard)

from typing import Dict, List, Tuple


tiles_map: Dict[Tuple[bool,bool,bool,bool],str] = {
    (False,True,False,True): 'F',
    (False,True,True,False): '7',
    (True,False,True,False): 'J',
    (True,False,False,True): 'L',
    (True,True,False,False): '|',
    (False,False,True,True): '-'
}

print_times: Dict[str,int] = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}


with open('Day09/input.txt') as f:
    grid = [list(line.strip()) for line in f]


def print_grid(grid: List[List[str]]):
    for line in grid:
        print(''.join(line))



height = len(grid)
width = len(grid[0])

progress = True
while progress:
    progress = False

    for i in range(height):
        for j in range(width):
            if grid[i][j] != '.':
                continue
            # look at the neighbors
            ## UPPER
            connects: List[bool | None] = []
            if 0 <= i-1 < height:
                # check the above cell
                if grid[i-1][j] == '.':
                    connects.append(None)
                elif grid[i-1][j] in {'|','F','7'}:
                    connects.append(True)
                else:
                    connects.append(False)
            else:
                # off the edge
                connects.append(False)
            ## LOWER
            if 0 <= i+1 < height:
                # check the above cell
                if grid[i+1][j] == '.':
                    connects.append(None)
                elif grid[i+1][j] in {'|','L','J'}:
                    connects.append(True)
                else:
                    connects.append(False)
            else:
                # off the edge
                connects.append(False)
            ## LEFT
            if 0 <= j-1 < width:
                # check the above cell
                if grid[i][j-1] == '.':
                    connects.append(None)
                elif grid[i][j-1] in {'-','F','L'}:
                    connects.append(True)
                else:
                    connects.append(False)
            else:
                # off the edge
                connects.append(False)
            ## RIGHT
            if 0 <= j+1 < width:
                # check the above cell
                if grid[i][j+1] == '.':
                    connects.append(None)
                elif grid[i][j+1] in {'-','7','J'}:
                    connects.append(True)
                else:
                    connects.append(False)
            else:
                # off the edge
                connects.append(False)

            assert len(connects) == 4

            falses = connects.count(False)
            trues = connects.count(True)
            unknowns = connects.count(None)
            # figure out if we can deduce it
            if falses == 2:
                # obstruction on two sides, will be trace on the other two
                tile = tiles_map[tuple(True if x is None else x for x in connects)] # pyright: ignore[reportArgumentType]
                grid[i][j] = tile
                progress = True
            elif trues == 2:
                tile = tiles_map[tuple(False if x is None else x for x in connects)] # pyright: ignore[reportArgumentType]
                grid[i][j] = tile
                progress = True
            elif unknowns > 2:
                pass
            elif falses == 1 and trues == 1:
                pass
            else:
                print(falses, trues, unknowns)
                print(connects)
                print_grid(grid)
                exit()

# calculate time
time = 0
for i,l in enumerate(grid):
    for j,c in enumerate(l):
        if c not in {'.','#'}:
            time += print_times[c]*(1+i+1000*j)

print('Part 1:',time)


# print(sum(l.count('.') for l in grid))
