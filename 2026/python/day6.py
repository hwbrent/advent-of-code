import os
import sys
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/6
# Input URL:   https://adventofcode.com/2026/day/6/input


Input = Any


DEBUG = False


def dprint(*args, **kwargs):
    """Debug print"""
    if DEBUG:
        print(*args, **kwargs)


def parse_raw_input(input: str) -> Input:
    input = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

    id_edges = {}
    for line in input.strip().split(os.linesep):
        # e.g. 945-900,1012

        # e.g. ['945', '900,1012']
        id, rest = line.split("-")

        # e.g. ['900', '1012']
        rest = rest.split(",")

        if id not in id_edges:
            id_edges[id] = set()

        for other_id in rest:
            id_edges[id].add(other_id)

            if other_id not in id_edges:
                id_edges[other_id] = set()
            id_edges[other_id].add(id)

    return id_edges


def part1(input: Input) -> int:
    global DEBUG
    DEBUG = True
    answer = 0

    # corners have 2 connections
    # non-corner sides have 3 connections
    # anything inside the grid has 4 connections

    corners = [key for key, value in input.items() if len(value) == 2]
    sides = [key for key, value in input.items() if len(value) == 3]
    inner = [key for key, value in input.items() if len(value) == 4]

    dprint("corners :", corners)
    dprint("sides   :", sides)
    dprint("inner   :", inner)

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
