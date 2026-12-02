

from typing import Callable, Iterator, List, Set


def reachable[T](initial: T, neighbors: Callable[[T],Iterator[T]]) -> Set[T]:
    """Returns a set of all elements that are reachable from initial"""

    queue = [initial]
    reachable: Set[T] = {initial}

    while queue:
        node = queue.pop()

        for new in neighbors(node):
            if new not in reachable:
                reachable.add(new)
                queue.append(new)
    

    return reachable

def count_components[T](nodes: Set[T], neighbors: Callable[[T],Iterator[T]]) -> int:
    """Returns a count of all connected components
    I think there are some limititaions like the edges have to be bidirectional
    This code does not check any of that. It assumes that an edge one way is good enough.
    
    This function does not keep the list of connected components, just keeps the count. Much more efficient for memeory"""

    components = 0
    while nodes:
        node = nodes.pop()
        # get all matching
        component = reachable(node, neighbors)
        nodes.difference_update(component)
        components += 1

    return components



def all_components[T](nodes: Set[T], neighbors: Callable[[T],Iterator[T]]) -> List[Set[T]]:
    """Returns a list of all connected components
    I think there are some limititaions like the edges have to be bidirectional
    This code does not check any of that. It assumes that an edge one way is good enough."""

    components: List[Set[T]] = []
    while nodes:
        node = nodes.pop()
        # get all matching
        component = reachable(node, neighbors)
        nodes.difference_update(component)
        components.append(component)

    return components
