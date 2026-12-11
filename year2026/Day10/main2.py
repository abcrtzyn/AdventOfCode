
# there is always a blank line between the grids
# the @ is always an the top left corner
# the S is always the bottom right corner

# so parsing, split by blank lines


from functools import partial
from typing import Dict, Iterator, List, Tuple

from python_utils.graph_traversals.shortest_path import a_star


def neighbors_individual(grid: List[str], point: Tuple[int,int], _score: int) -> Iterator[Tuple[int, Tuple[int,int]]]:
    x,y = point
    for xoff, yoff in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx = x + xoff
        ny = y + yoff

        if grid[nx][ny] != '#':
            yield 1,(nx,ny)

def h_individual(a: Tuple[int,int], b: Tuple[int,int]):
    # straight up manhattan distance
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def full_distances(grid: List[str], goal: Tuple[int,int]) -> Dict[Tuple[int,int],int]:

    path_dist: Dict[Tuple[int,int],int] = {goal: 0}
    queue: List[Tuple[int,int]] = [goal]

    while queue:
        point = queue.pop(0)

        for nscore, npoint in neighbors_individual(grid, point, 0):
            if npoint not in path_dist:
                path_dist[npoint] = path_dist[point] + nscore
                queue.append(npoint)

    return path_dist
        



def neighbors_group(move: int, grid: List[str], coord: Tuple[Tuple[int,int],...],_score: int) -> Iterator[Tuple[int, Tuple[Tuple[int,int],...]]]:
    for xoff, yoff in [(-1,0),(1,0),(0,-1),(0,1)]:
        new_coords: List[Tuple[int,int]] = []
        progress = False
        for x,y in coord:
            nx = x + xoff
            ny = y + yoff
            if grid[nx][ny] != '#':
                progress = True
                new_coords.append((nx,ny))
            else:
                # coordinate wont change
                new_coords.append((x,y))
        if progress:
            yield move, tuple(new_coords)

def h_group(dist_matrixs: List[Dict[Tuple[int,int],int]], b: Tuple[Tuple[int,int],...]):
    # using max is better than sum, by like 40 seconds to 2 seconds
    return max(distance[point] for distance, point in zip(dist_matrixs, b))
    

with open('Day10/input.txt') as f:
    text = f.read().strip()
regions_text = text.split('\n\n')

part1_score = 1
part2_score = 1

for rtext in regions_text:
    grid = rtext.split('\n')
    height = len(grid)
    length = len(grid[0])
    ats: List[int] = []
    starting = 0
    while True:
        res = grid[1].find('@',starting)
        if res == -1:
            break
        ats.append(res)
        starting = res+1

    ss: List[int] = [x-2 for x in ats]
    ss = ss[1:] + [length-2]

    print(ats)

    # for part 2, create a distance map for each from each cell 
    distances: List[Dict[Tuple[int,int],int]] = []
    for end in ss:
        distances.append(full_distances(grid,(height-2,end)))


    dist = 0
    for distance, start in zip(distances, ats):
        dist += distance[(1,start)]
    
    part1_score *= dist

    # now part2
    # all the robots more if they can, one big coordinate object.
    start_coordinate = tuple((1,x) for x in ats)
    end_coordinate = tuple((height-2,x) for x in ss)
    move = len(ats)

    res = a_star(start_coordinate,lambda x: x == end_coordinate, partial(neighbors_group,1,grid),partial(h_group,distances))
    if res is None:
        print('could not find a path')
        exit(1)

    part2_score *= res

print('Part 1:',part1_score)
print('Part 2:',part2_score)
