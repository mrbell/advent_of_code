from typing import List, Tuple, Callable, Dict
import helper
from textwrap import dedent


waypoints = "roygbv"
Nw = len(waypoints)


def assertion_loop(fn: Callable, test_inputs: List[str], test_values: List[int]):

    for ti, tv in zip(test_inputs, test_values):
        p1 = fn(ti)
        print(ti, tv, p1)
        assert p1 == tv


def aggregate_moves(moves: str) -> Dict[str, int]:

    move_counts = {}

    for m in moves:
        if m not in move_counts:
            move_counts[m] = 1
        else:
            move_counts[m] += 1

    return move_counts


def advance(pointer: int) -> int:
    return (pointer + 1) % Nw


def waypoint_index(waypoint: str) -> int:
    return waypoints.find(waypoint)


def distance_to(w_from: str, w_to: str) -> int:

    if w_from == w_to:
        return Nw

    pointer = waypoint_index(w_from)
    dist = 0
    while waypoints[pointer] != w_to:
        dist += 1
        pointer = advance(pointer)

    return dist    


def get_distances(current_waypoint: str, moves: Dict[str, int]) -> Dict[str, int]:
    dists = {}
    for k in moves:
        dists[k] = distance_to(current_waypoint, k)
    return dists


def part1(puzzle_input: str) -> int:

    pointer = 0
    dist = 0

    for c in puzzle_input:
        pointer = advance(pointer)
        dist += 1
        while waypoints[pointer] != c:
            pointer = advance(pointer)
            dist += 1
    return dist


def part2(puzzle_input: str) -> int:

    current_waypoint = waypoints[0]
    dist = 0
    moves = aggregate_moves(puzzle_input)

    while moves:

        distances = get_distances(current_waypoint, moves)
        next_waypoint, dist_to_next = max([(k, distances[k]) for k in distances], key=lambda x: x[1])
        
        if next_waypoint != current_waypoint:
            dist += dist_to_next
            moves[next_waypoint] -= 1
        dist += moves[next_waypoint] * Nw

        current_waypoint = next_waypoint
        _ = moves.pop(next_waypoint)

    return dist



if __name__ == '__main__':
    ### THE TESTS
    test_inputs = [
        "obbvb",
        "roygbv",
        "vbgyor",
        "vvvvvv"
    ]
    test_values = [
        16, 11, 30, 35
    ]
    print("Part 1 tests")
    assertion_loop(part1, test_inputs, test_values)


    test_inputs = [
        'rybryb',
        'vrvbvg',
        'groovyyoyo',
        'roygbvroygbvroygbv'
    ]
    test_values = [
        32, 33, 55, 103
    ]
    print("Part 2 tests")
    assertion_loop(part2, test_inputs, test_values)

    ### THE REAL THING
    puzzle_input = helper.read_input()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
