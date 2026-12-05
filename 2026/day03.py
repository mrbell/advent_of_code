from typing import List, Tuple
from math import atan2, cos, sin
import helper
from textwrap import dedent


tree = '#'
ground = '.'


def grid_to_list(forest: List[str]) -> List[Tuple[int, int, str]]:
    cells = []
    for row_num, row in enumerate(forest):
        for col_num, cell in enumerate(row):
            if cell == tree:
                cells.append((row_num, col_num))
    return cells


def part1(puzzle_input: List[str]) -> int:
    
    forest = puzzle_input
    square_count = 0

    for tlc_row, top_row in enumerate(forest[:-1]):
        for tlc_col, tlc_cell in enumerate(top_row[:-1]):
            if tlc_cell == tree:
                # Candidate top left corner of square of trees
                for trc_col, trc_cell in enumerate(top_row[tlc_col+1:], start=(tlc_col+1)):
                    if trc_cell == tree:
                        # Candidate top right corner of square of trees
                        side_len = trc_col - tlc_col
                        blc_row = tlc_row + side_len
                        if blc_row < len(forest) and forest[blc_row][tlc_col] == tree and forest[blc_row][trc_col] == tree:
                            square_count += 1

    return square_count


def part2(puzzle_input: str) -> int:
    
    forest = puzzle_input

    tree_cells = grid_to_list(forest)
    tree_cells = set(tree_cells)

    squares = 0

    for tlc in tree_cells:
        trc_candidates = [tc for tc in tree_cells if tc[0] >= tlc[0] and tc[1] > tlc[1]]
        for trc in trc_candidates:
            trc_row, trc_col = trc
            tlc_row, tlc_col = tlc

            d_row, d_col = (trc_row - tlc_row), (trc_col - tlc_col)

            blc_row, blc_col = (tlc_row + d_col), (tlc_col - d_row)
            brc_row, brc_col = (blc_row + d_row), (blc_col + d_col)

            if (blc_row, blc_col) in tree_cells and (brc_row, brc_col) in tree_cells:
                squares += 1

    return squares            


if __name__ == '__main__':
    ### THE TESTS
    test_input = """#####
#####
#####
#####
#####""".split('\n')

    assert part1(test_input) == 30

    forest = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""".split('\n')

    assert part2(forest) == 6

    ### THE REAL THING
    puzzle_input = helper.read_input_lines()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
