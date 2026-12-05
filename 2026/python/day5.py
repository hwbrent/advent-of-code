import os
import sys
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
    return input.strip().replace("[", "").replace("]", "").split()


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
    answer = 0
    return answer


def part2(input: Input) -> int:
    global DEBUG
    answer = 0
    return answer


def main():
    utils.handle(part1)
    utils.handle(part2)


if __name__ == "__main__":
    main()
