from typing import List, Tuple, Set
import helper
from itertools import product
from textwrap import dedent


def parse_buttons(button_specs: str) -> List[str]:
    button_specs_list = [b[1:-1] for b in button_specs.split(' ')]
    buttons = []
    for button_spec in button_specs_list:
        if button_spec == "bksp":
            buttons.append(BkspButton())
        elif button_spec == "oct":
            buttons.append(OctButton())
        elif '*' in button_spec:
            buttons.append(MultButton(button_spec.replace('*', '')))
        elif '/' in button_spec:
            buttons.append(DivButton(button_spec.replace('/', '')))
        elif '->' in button_spec:
            buttons.append(ReplaceButton(*button_spec.split('->')))
        else:
            buttons.append(DigitButton(button_spec))

    return buttons 


class Button:

    max_digits = 4

    def _press(self, screen: str) -> str:
        raise NotImplementedError()
    
    def press(self, screen: str) -> str:
        new_screen = self._press(screen)
        if len(new_screen) > self.max_digits:
            new_screen = screen
        return new_screen


class DigitButton(Button):
    def __init__(self, digit: str):
        self.digit = digit

    def _press(self, screen: str) -> str:
        if screen == '0':
            return self.digit
        return screen + self.digit


class MultButton(Button):
    def __init__(self, digit: str): 
        self.digit = int(digit)

    def _press(self, screen: str) -> str:
        return str(int(screen) * self.digit)


class DivButton(Button):
    def __init__(self, digit: str):
        self.digit = int(digit)

    def _press(self, screen: str) -> str:
        return str(int(screen) // self.digit)


class ReplaceButton(Button):
    def __init__(self, from_digit: str, to_digit: str):
        self.from_digit = from_digit
        self.to_digit = to_digit

    def _press(self, screen: str) -> str:
        return screen.replace(self.from_digit, self.to_digit)


class OctButton(Button):
    def _press(self, screen: str) -> str:
        dec_val = int(screen)
        return str(oct(dec_val))[2:]        


class BkspButton(Button):
    def _press(self, screen: str) -> str:
        if len(screen) <= 1:
            return '0'
        return screen[:-1]


class FancyMicrowave:


    def __init__(self, buttons: List[Button]):
        self.screen = '0'
        self.buttons = buttons

    def press_buttons(self):
        for button in self.buttons:
            self.screen = button.press(self.screen)


def find_all_numbers(buttons: List[Button], max_inputs: int = 3):

    digits = [0]
    for n in range(1, max_inputs + 1):
        button_combos = product(buttons, repeat=n)

        for button_combo in button_combos:
            microwave = FancyMicrowave(button_combo)
            microwave.press_buttons()
            digits.append(int(microwave.screen))

    return sum(set(digits))


def part1(puzzle_input: str) -> int:
    buttons = parse_buttons(puzzle_input)
    return find_all_numbers(buttons)


def crawl_all_numbers(buttons: List[Button], screen: str, visited_numbers: Set[int]) -> Set[int]:

    if int(screen) in visited_numbers:
        return visited_numbers

    visited_numbers.add(int(screen))

    for button in buttons:
        new_screen = button.press(screen)
        visited_numbers = crawl_all_numbers(buttons, new_screen, visited_numbers)

    return visited_numbers


def part2(puzzle_input: str) -> int:
    import sys
    sys.setrecursionlimit(10000)

    buttons = parse_buttons(puzzle_input)
    numbers = set()
    numbers = crawl_all_numbers(buttons, '0', numbers)

    return sum(numbers)


if __name__ == '__main__':
    ### THE TESTS
    test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    button = MultButton('11')
    assert button.press('123') == '1353'
    button = DivButton('7')
    assert button.press('118') == '16'
    button = BkspButton()
    assert button.press('118') == '11'
    assert button.press('1') == '0'
    button = DigitButton('7')
    assert button.press('0') == '7'
    assert button.press('113') == '1137'
    button = OctButton()
    assert button.press('123') == '173'
    button = ReplaceButton('7', '1')
    assert button.press('769') == '169'

    assert part1(test_input) == 4268

    assert part2(test_input) == 35332647

    ### THE REAL THING
    puzzle_input = helper.read_input()
    print(f'Part 1: {part1(puzzle_input)}')
    print(f'Part 2: {part2(puzzle_input)}')
