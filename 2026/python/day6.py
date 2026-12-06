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


def create_example() -> str:
    # hyphens for human readability. removed below
    lights = """
a-b-c-d-e
f-g-h-i-j
k-l-m-n-o
p-q-r-s-t
u-v-w-x-y
""".replace("-", "")

    input_list = [[char for char in row] for row in lights.strip().split(os.linesep)]

    input_str = ""

    for i_row, row in enumerate(input_list):
        # input_line = ""

        for i_col, value in enumerate(row):
            above = None
            below = None
            left = None
            right = None

            above = input_list[i_row - 1][i_col] if i_row >= 1 else ""
            left = input_list[i_row][i_col - 1] if i_col >= 1 else ""

            below = input_list[i_row + 1][i_col] if i_row < len(input_list) - 1 else ""
            right = input_list[i_row][i_col + 1] if i_col < len(input_list) - 1 else ""
            # print(above, below)

            # print(f"  {above or ''}  ")
            # print(f"{left or ''} {value} {right or ''}")
            # print(f"  {below or ''} ")
            # print()
            others = [v for v in [above, below, left, right] if v]

            input_line = f"{value}-{','.join(others)}{os.linesep}"
            input_str += input_line

    # print(input_str)
    return input_str


def parse_raw_input(input: str) -> Input:
    #     input = """
    # 7-8
    # 6-9,8
    # 1-4,6
    # 5-7,6,2
    # 9-2,4
    # 3-1
    # 8-3
    # """
    input = create_example()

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
    dprint()

    # Figure out two sides:
    # - choose one corner
    # - expand out from that one corner in both directions until you hit the other corners
    # - measure how many lights are between the corners
    # - use that to know the height/width of the grid
    # - the middle light is at height/2, width/2

    corner = corners[0]
    dprint("corner:", corner)

    dims = []

    for i, corner_direct_connection in enumerate(input[corner]):
        dim_data = {}

        # keep finding lights on this side of the grid until we can't find any more
        traversed = []
        current_light = corner_direct_connection
        while True:
            traversed.append(current_light)
            next_on_side = next(
                (
                    light
                    for light in sides
                    if light not in traversed and light in input[current_light]
                ),
                None,
            )
            if not next_on_side:
                break
            current_light = next_on_side

        # Figure out which light is at the centre of this side
        len_side = len(traversed)
        side_centre_light = traversed[len_side // 2]

        dprint(
            f"side {i+1} lights: {traversed}, centre: {side_centre_light}, length: {len_side}"
        )

        dim_data["lights"] = traversed
        dim_data["length"] = len_side

        dims.append(dim_data)

    this_dim, other_dim = dims
    next_centres = [this_dim["lights"][dim_data["length"] // 2]]
    dprint(next_centres[-1])
    for _ in range((other_dim["length"] // 2) + 1):
        # remove all the lights on this sid

        next_centre = next(
            light
            for light in inner
            if next_centres[-1] in input[light] and light not in next_centres
        )
        dprint(next_centre)

        next_centres.append(next_centre)

    return next_centres[-1]


def part2(input: Input) -> int:
    global DEBUG
    answer = 0
    return answer


def main():
    utils.handle(part1)
    utils.handle(part2)
    # create_example()


if __name__ == "__main__":
    main()
