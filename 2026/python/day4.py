import os
import sys
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/4
# Barcodes URL:   https://adventofcode.com/2026/day/4/input


Barcode = str  # any number of chars from the set 'roygbv?'
Barcodes = list[Barcode]


DEBUG = False


def dprint(*args, **kwargs):
    """Debug print"""
    if DEBUG:
        print(*args, **kwargs)


def parse_raw_input(input: str) -> Barcodes:
    return [barcode for barcode in input.strip().split(os.linesep)]


def part1(barcodes: Barcodes) -> int:
    """
    Figure out the fewest number of instructions required to reprint each barcode in the
    list. What is the total number of required instructions?

    <hr>

    So basically we're trying to find potential repeating substrings within a barcode

    eg1: rgbrgbrgbr
    rgb -> [rgb][rgb][rgb]r
    gbr -> r[gbr][gbr][gbr]

    eg2: ?rv
    vr -> [vr]v
    rv -> ?[rv] (doesnt matter what ? is here)

    eg3: o??v???y
    ovyvo -> [ovyvo]??y
    vyyyy -> o??[vyyyy]

    eg4: ??bg?v??
    bvbg -> [bvbg][bvbg]
    ovbg -> [ovbg][ovbg]

    The pattern is that you want to find the shortest possible substring that repeats
    within the given template
    """
    global DEBUG
    print(barcodes)
    total_instructions = 0
    return total_instructions


def part2(barcodes: Barcodes) -> int:
    global DEBUG
    total_instructions = 0
    return total_instructions


def main():
    utils.handle(part1)
    utils.handle(part2)


if __name__ == "__main__":
    main()
