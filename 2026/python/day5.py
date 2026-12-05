import os
import sys
import itertools as it
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/5
# Input URL:   https://adventofcode.com/2026/day/5/input


Input = Any


DEBUG = False


def dprint(*args, **kwargs):
    """Debug print"""
    if DEBUG:
        print(*args, **kwargs)


def parse_raw_input(input: str) -> Input:
    # input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    return input.strip().split()


def get_button_action(raw_string: str):
    """
    Takes in the string representation of a button, and returns a function which enacts
    the button's functionality

    Example:
    ```
    number = 10
    action = get_button_action('bksp')
    print(action(number))  # 1
    ```
    """
    func = None

    raw_string = raw_string.replace("[", "").replace("]", "")

    if raw_string == "oct":
        # replaces the value with the digits of its octal representation
        func = lambda num: int(str(oct(num)).replace("0o", ""))
    elif raw_string == "bksp":
        # removes the rightmost digit of the value
        func = lambda num: int(
            str(num)[:-1] or 0
        )  # if all digits removed, fall back on 0
    elif "->" in raw_string:
        # replaces all instances of A in the value with B
        str_nums = raw_string.replace("->", " ")
        str_num1, str_num2 = str_nums.split()
        func = lambda num: int(str(num).replace(str_num1, str_num2))
    elif "/" in raw_string:
        # divides the value by A, rounded down
        factor = int(raw_string.replace("/", ""))
        func = lambda num: num // factor
    elif "*" in raw_string:
        # multiplies the value by A
        factor = int(raw_string.replace("*", ""))
        func = lambda num: num * factor
    else:
        # appends A to the value
        A = int(raw_string)
        func = lambda num: int(str(num) + str(A))
    return func


def part1(input: Input) -> int:
    """
    Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?

    <hr>

    [9] [*9] [/2] [1->9] [oct] [bksp]

    0: (no buttons pushed)

    9:   [9]

    99:  [9][9]
    999: [9][9][9]
    891: [9][9][*9]
    49:  [9][9][/2]
    143: [9][9][oct]

    81:  [9][*9]
    819: [9][*9][9]
    729: [9][*9][*9]
    40:  [9][*9][/2]
    89:  [9][*9][1->9]
    121: [9][*9][oct]
    8:   [9][*9][bksp]

    4:   [9][/2]
    36:  [9][/2][*9]
    2:   [9][/2][/2]

    11:  [9][oct]
    119: [9][oct][9]
    5:   [9][oct][/2]
    13:  [9][oct][oct]
    1:   [9][oct][bksp]
    """
    global DEBUG
    DEBUG = False
    answer = 0

    reachable_display_values = set()

    combo_display_values = []

    # for each number of possible button presses (up to the max of 3 as stated in the
    # problem)
    for num_presses in range(1, 4):
        # get every possible combination of button presses of this length
        # (originally use it.permutations, but that doesn't use repeats, so combos like
        # [9][/2][/2] were missed)
        combos = it.product(input, repeat=num_presses)

        for combo in combos:
            # whether this combo has a button press which does nothing.
            # e.g. [*9] would be 0*9 which is just 0.
            had_useless_step = False

            # press each button in the combo, and get the resulting number on the microwave
            display_value = 0  # initial number with no presses
            for button in combo:
                display_value_before = display_value

                action = get_button_action(button)
                display_value = action(display_value)

                had_useless_step = display_value == display_value_before

            # ignore combo that has a button press which does nothing.
            # the examples don't list such combos, so we leave them out here too
            if had_useless_step:
                continue

            # avoid counting a display value that is achievable by multiple combos more than once.
            # e.g. 99 can (apparently) be achieved by:
            # [9][9]
            # [9][oct][*9]
            # [9][oct][1->9]
            if display_value != 0 and display_value not in reachable_display_values:
                reachable_display_values.add(display_value)

                # dprint(combo, "\t", display_value)
                combo_display_values.append([combo, display_value])

                answer += display_value

    # print each display value as shown in AoC: for the example, it's like this:
    # 1: [9][oct][bksp]
    # 2: [9][/2][/2]
    # 4: [9][/2]
    for combo, display_value in sorted(combo_display_values, key=lambda x: x[1]):
        dprint(f"{display_value}: ", end="")
        for button in combo:
            dprint(button, end="")
        dprint()

    return answer


def part2(input: Input) -> int:
    """
    What is the sum of every number reachable in any number of button presses?

    <hr>

    No longer a hard cap on the number of button presses. The restriction is that the
    resulting number just has to be 4 digits or less
    """
    global DEBUG
    DEBUG = True

    reachable_display_values = set()

    def recurse(current_combo=[], answer=0):
        for button in input:
            # see what the result would be with this new button in the combo
            new_combo = [*current_combo, button]

            # whether this combo has a button press which does nothing.
            # e.g. [*9] would be 0*9 which is just 0.
            had_useless_step = False

            # press each button in the combo, and get the resulting number on the microwave
            display_value = 0  # initial number with no presses
            for button in new_combo:
                display_value_before = display_value

                action = get_button_action(button)
                display_value = action(display_value)

                had_useless_step = display_value == display_value_before

            is_too_long = len(str(display_value)) > 4
            already_found = display_value in reachable_display_values
            if had_useless_step or is_too_long or already_found:
                continue

            answer += display_value
            reachable_display_values.add(display_value)

            every_display_number_reached = len(reachable_display_values) == 10_000
            if every_display_number_reached:
                return

            recurse(new_combo, answer)

    answer = None
    try:
        answer = recurse()
    except:
        dprint(len(reachable_display_values))

    return answer


def main():
    utils.handle(part1)  # 19872 (0.007343292236328125 seconds)
    utils.handle(part2)


if __name__ == "__main__":
    main()
