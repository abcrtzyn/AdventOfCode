
# make the grid, just List[str]
with open('Day03/input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows = len(grid)
cols = len(grid[0])


square_count = 0

for r1, row1 in enumerate(grid):
    for c1 in range(cols):
        if row1[c1] == '.':
            continue
        for c2 in range(c1+1,cols):
            if row1[c2] == '.':
                continue
            # both (r1,c1) and (r1,c2) are trees
            r2 = r1+c2-c1
            if r2 >= rows:
                break # breaking because c2 will only increase, r2 will also increase
            
            row2 = grid[r2]
            if row2[c1] == '#' and row2[c2] == '#':
                # that makes a square
                square_count += 1

print('Part 1:',square_count)

# this iterates through every cell left to right top to bottom starting from the start point
# and yields all the tree cells
def tree_iterator(start_row: int, start_col: int):
    for r in range(start_row,rows):
        # on the first row, do just start_col onward, otherwise, do all the columns
        for c in range(start_col,cols) if r == start_row else range(cols):
            if grid[r][c] == '#':
                yield (r,c)


square_count = 0

for (r1,c1) in tree_iterator(0,0):
    for (r2,c2) in tree_iterator(r1,c1):
        if r1 == r2 and c1 == c2:
            continue
        # rotate point 2 about point 1 90 degrees clockwise to get point 3
        dr = r2 - r1
        dc = c2 - c1
        r3 = r1 + dc
        c3 = c1 - dr
        # and point 4 is 1 about 2 90 degrees widdershins
        r4 = r2 + dc
        c4 = c2 - dr
        # check if the points are in the grid
        if not (0 <= r3 < rows and 0 <= r4 < rows and 0 <= c3 < cols and 0 <= c4 < cols):
            continue
        if grid[r3][c3] == '#' and grid[r4][c4] == '#':
            square_count += 1

# every square is counted twice, at least it's consistent.

print('Part 2:',square_count // 2)
