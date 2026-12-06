from typing import List, Tuple, Set
import helper
from textwrap import dedent


colors = "roygbv"
wild = '?'


def get_unique_colors(barcode: str) -> Set[str]:
    return set(barcode.replace(wild, ""))


def test_instruction(instruction: str, barcode: str) -> bool:

    assert wild not in instruction

    n_i = len(instruction)
    n_b = len(barcode)

    pointer_i = 0
    pointer_b = 0
    
    while pointer_b < n_b:
        if barcode[pointer_b] != wild and barcode[pointer_b] != instruction[pointer_i]:
            return False

        pointer_b += 1
        pointer_i = (pointer_i + 1) % n_i

    return True


def permute_instructions(candidate_instruction: str, unique_chars: List[str]) -> List[str]:
    if wild not in candidate_instruction:
        return [candidate_instruction]

    candidate_instructions = []

    for i, char in enumerate(candidate_instruction):
        if char != wild:
            continue
        for unique_char in unique_chars:
            new_candidate_instruction = candidate_instruction[:i] + unique_char + candidate_instruction[i+1:]
            if len(get_unique_colors(new_candidate_instruction.replace(wild, ''))) + new_candidate_instruction.count(wild) >= len(unique_chars):
                candidate_instructions.extend(permute_instructions(new_candidate_instruction, unique_chars))

    return list(set(candidate_instructions))


def min_instructions(barcode: str) -> int:

    unique_colors = get_unique_colors(barcode)
    min_instruction_length = len(unique_colors)
    instruction_length = min_instruction_length
    barcode_length = len(barcode)

    if instruction_length < 2:
        return 1

    while instruction_length < barcode_length:
        candidate_instruction = barcode[:instruction_length]

        if len(
            get_unique_colors(candidate_instruction.replace(wild, ''))
        ) + candidate_instruction.count(wild) >= min_instruction_length: 

            if wild not in candidate_instruction and test_instruction(candidate_instruction, barcode):
                return instruction_length
            elif wild in candidate_instruction:
                new_candidate_instructions = permute_instructions(candidate_instruction, unique_colors)

                for new_candidate_instruction in new_candidate_instructions:
                    if test_instruction(new_candidate_instruction, barcode):
                        return instruction_length

        instruction_length += 1

    return barcode_length


def min_instructions_better(barcode: str) -> int:

    unique_colors = get_unique_colors(barcode)
    min_instruction_length = len(unique_colors)
    instruction_length = min_instruction_length
    barcode_length = len(barcode)

    if instruction_length < 2:
        return 1

    while instruction_length < barcode_length:
        candidate_instruction = barcode[:instruction_length]
        candidate_instruction_length = len(candidate_instruction)

        match_found = True 
        for i, c in enumerate(candidate_instruction):
            test = set(barcode[i::candidate_instruction_length].replace(wild, ''))
            if len(test) > 1 or ((c != wild) and (c not in test)):
                match_found = False
                break

        if match_found:
            break

        instruction_length += 1

    return instruction_length


def part1(puzzle_input: List[str]) -> int:
    return sum(min_instructions(barcode) for barcode in puzzle_input)


def part2(puzzle_input: List[str]) -> int:

    barcode = ''.join(puzzle_input)
    return min_instructions_better(barcode)


if __name__ == '__main__':
    ### THE TESTS
    test_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".split('\n')

    assert len(get_unique_colors(test_input[0])) == 3
    assert len(get_unique_colors(test_input[1])) == 2

    assert test_instruction('rgb', test_input[0])
    assert test_instruction('rgb', 'r?brgb?gbr')

    assert min_instructions(test_input[-1]) == 1
    assert min_instructions(test_input[-2]) == 1
    assert min_instructions(test_input[0]) == 3

    assert part1(test_input) == 16

    test_input = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".split('\n')

    assert part2(test_input) == 16

    ### THE REAL THING
    puzzle_input = helper.read_input_lines()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
