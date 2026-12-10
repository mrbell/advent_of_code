from typing import List, Tuple, Dict
import helper
from collections import defaultdict 
from textwrap import dedent


type Graph = Dict[int, List[int]]
type Grid = Dict[int, Tuple[int, int]]


def parse_line(line: str) -> Tuple[int, List[int]]:
    node, neighbors = line.split('-')
    node = int(node)
    neighbors = [int(n) for n in neighbors.split(',')] 
    return node, neighbors


def parse_input(puzzle_input: List[str]) -> List[Tuple[int, List[int]]]:
    return [parse_line(i) for i in puzzle_input]


def build_graph(instructions: List[Tuple[int, List[int]]]) -> Graph:
    graph = defaultdict(set)
    for instruction in instructions:
        node, neighbors = instruction

        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    return {k: list(graph[k]) for k in graph}


def find_corner(graph: Graph) -> int:
    corners = []
    for k in graph:
        if len(graph[k]) == 2:
            corners.append(k)

    if len(corners) == 0:
        raise Exception('No corner found')

    return corners[0]


def find_row_neighbor(node: int, grid: Grid, graph: Graph) -> int:
    neighbors_not_in_grid = [n for n in graph[node] if n not in grid]
    if len(neighbors_not_in_grid) == 0:
        return -1  # Last cell, we're done
    if len(neighbors_not_in_grid) == 1:
        rem = len(graph) - len(grid)
        n_cols = max(grid[k][0] for k in grid) + 1
        if rem >= n_cols:
            return -1  # end of the row
        else:
            # I'm in the last row
            # The next in the row is the only neighbor not already in the grid
            return neighbors_not_in_grid[0]

    assert len(neighbors_not_in_grid) == 2

    neighbor_neighbor_in_grid_count = []
    neighbor_neighbor_not_in_grid_count = []
    for n in neighbors_not_in_grid:
        neighbors_neighbors_not_in_grid = [nn for nn in graph[n] if nn not in grid]
        neighbor_neighbor_not_in_grid_count.append(len(neighbors_neighbors_not_in_grid))

        neighbors_neighbors_in_grid = [nn for nn in graph[n] if nn in grid]
        neighbor_neighbor_in_grid_count.append(len(neighbors_neighbors_in_grid))

    if neighbor_neighbor_in_grid_count[0] == neighbor_neighbor_in_grid_count[1]:
        return neighbors_not_in_grid[0] if neighbor_neighbor_not_in_grid_count[0] < neighbor_neighbor_not_in_grid_count[1] else neighbors_not_in_grid[1]
    else:
        return neighbors_not_in_grid[0] if neighbor_neighbor_in_grid_count[0] > neighbor_neighbor_in_grid_count[1] else neighbors_not_in_grid[1]


def find_next_row_start(y: int, grid: Grid, graph: Graph) -> int:

    if len(grid) == len(graph):
        return -1

    # Find start of last row
    for node in grid:
        if grid[node] == (0, y - 1):
            break

    neighbors_not_in_grid = [n for n in graph[node] if n not in grid]
    assert len(neighbors_not_in_grid) < 2

    return neighbors_not_in_grid[0]


def part1(puzzle_input: List[str]) -> int:
    instructions = parse_input(puzzle_input)
    graph = build_graph(instructions)

    node = find_corner(graph)

    x, y = 0, 0
    grid = {node: (x, y)}
    # Pick on of the neighbors as defining the x direction, doesn't matter which
    neighbor_along_row = graph[node][1]
    
    while True:  # Loop over rows
        while True:  # Loop over columns
            x += 1
            grid[neighbor_along_row] = (x, y)

            node = neighbor_along_row
            neighbor_along_row = find_row_neighbor(node, grid, graph)

            if neighbor_along_row < 0:
                x = 0
                y += 1
                break

        # Find next row
        node = find_next_row_start(y, grid, graph)

        if node < 0:
            break
        grid[node] = (x, y)

        neighbor_along_row = find_row_neighbor(node, grid, graph)

    n_x = max(grid[k][0] for k in grid) + 1
    n_y = max(grid[k][1] for k in grid) + 1

    c_x, c_y = n_x // 2, n_y // 2

    print(grid[1])
    print(grid[2])
    print(grid[3])
    if 2026 in grid:
        print('---')
        print(grid[2026])

    return [k for k in grid if grid[k] == (c_x, c_y)][0]


def part2(puzzle_input: List[str]) -> int:
    # I actually just brute forced this...
    # Tried different combinations of the initial corner and row direction
    # Found that one gave the right coordinates, but shifted by looking at 
    # printouts
    # Calculated the shift and then the correct answer
    pass


if __name__ == '__main__':
    ### THE TESTS
    test_input = dedent("""7-8
        6-9,8
        1-4,6
        5-7,6,2
        9-2,4
        3-1
        8-3""").split('\n')

    assert part1(test_input) == 6
    print()


    ### THE REAL THING
    puzzle_input = helper.read_input_lines()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
