import os
import sys
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/1
# Input URL:   https://adventofcode.com/2026/day/1/input


# a list of each container's ID number
Input = list[list[int]]


def parse_raw_input(input: str) -> Input:
    return [int(s) for s in input.strip().split(os.linesep)]


def multiply_three_ids(input: Input, is_most_common: bool) -> int:
    """
    Find the three most/least common ids and multiply them together
    """

    # get list with no repeats
    unique_ids = list(set(input))

    # for each id, pair it with the number of times it appears in the list
    counts = [[id, input.count(id)] for id in unique_ids]

    # sort so that the pairs with the ids that appear most/least frequently are at the start
    counts.sort(key=lambda arr: arr[1], reverse=is_most_common)

    # grab the three most/least common ids
    three_ids = [arr[0] for arr in counts[:3]]

    # multiply the ids together
    product = 1
    for id in three_ids:
        product *= id

    return product


def part1(input: Input) -> int:
    """
    Multiply together the three IDs which appear *most* often
    """
    return multiply_three_ids(input, True)


def part2(input: Input) -> int:
    """
    Multiply together the three IDs which appear *least* often
    """
    return multiply_three_ids(input, False)


def main():
    utils.handle(part1)  # 182499840 (0.010776042938232422 seconds)
    utils.handle(part2)  # 138043584 (0.009496688842773438 seconds)


if __name__ == "__main__":
    main()
