from collections import defaultdict
from typing import List, Tuple
import helper
from textwrap import dedent


def parse_ids(id_list: List[str]) -> List[int]:
    return [int(v) for v in id_list]


def identify_ids(id_list: List[int], most_common=True) -> int:
    """
    most_common: If True, return the product of the 3 most common
    ids in the `id_list`. Otherwise return the product of the 3 
    least common ids.
    """

    register = defaultdict(int)

    for n in id_list:
        register[n] += 1

    kv_pairs = [(k, register[k]) for k in register]

    kv_pairs = sorted(kv_pairs, reverse=most_common, key=lambda x: x[1])

    prod = 1
    for i in range(3):
        prod *= kv_pairs[i][0]

    return prod


def part1(puzzle_input: List[str]) -> int:
    num_list = parse_ids(puzzle_input)
    return identify_ids(num_list, True)


def part2(puzzle_input: str) -> int:
    num_list = parse_ids(puzzle_input)
    return identify_ids(num_list, False)


if __name__ == '__main__':
    ### THE TESTS
    test_input = dedent("""57
        57
        55
        57
        76
        78
        57
        45
        43
        78
        43
        76
        43
        78
        57
        45
        57
        76
        43
        43
        76""").split('\n')

    assert part1(test_input) == 186276
    assert part2(test_input) == 193050

    ### THE REAL THING
    puzzle_input = helper.read_input_lines()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
