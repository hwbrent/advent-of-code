import os
import sys
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/3
# Input URL:   https://adventofcode.com/2026/day/3/input


Input = list[list[str]]


DEBUG = False

TREE = "#"


def dprint(*args, **kwargs):
    """Debug print"""
    if DEBUG:
        print(*args, **kwargs)


def parse_raw_input(input: str) -> Input:
    # part 2
    #     input = """
    # ..#....
    # ....#..
    # .#....#
    # ...#...
    # #....#.
    # ..#....
    # ....#..
    # """
    #     input = """
    # #.###
    # .##.#
    # ##.##
    # .#.#.
    # .##.#
    # """
    return [[char for char in row] for row in input.strip().split(os.linesep)]


def part1(input: Input) -> int:
    """
    Count the number of times that four trees occur exactly at the four corners of a
    grid-aligned square
    """
    count_squares = 0

    len_rows = len(input)
    len_cols = len(input[0])
    max_side_length = min(len_rows, len_cols)

    for i_row_tl, row in enumerate(input):
        if i_row_tl == len_rows - 1:
            continue

        for i_col_tl, value in enumerate(row):
            if i_col_tl == len_cols - 1:
                continue

            if value != TREE:
                continue

            # top left corner is (row_tl, col_tl)

            # for each possible side length (e.g. 1, 2, etc.), check to see if a tree is
            # in each of the corresponding map locations relative to the top left tree
            this_max_side_length = max_side_length - max(i_row_tl, i_col_tl)
            for side_length in range(1, this_max_side_length):
                i_row_tr, i_col_tr = (i_row_tl, i_col_tl + side_length)
                i_row_bl, i_col_bl = (i_row_tl + side_length, i_col_tl)
                i_row_br, i_col_br = (i_row_tl + side_length, i_col_tl + side_length)

                value_tr = input[i_row_tr][i_col_tr]
                value_bl = input[i_row_bl][i_col_bl]
                value_br = input[i_row_br][i_col_br]

                if value_tr == value_bl == value_br == TREE:
                    count_squares += 1

    return count_squares


def part2(input: Input) -> int:
    """
    Your job is once again to count squares, but now, you'll need to include squares at
    any rotation
    """
    count_squares = 0

    count_rows = len(input)
    count_cols = len(input[0])
    in_bounds = lambda tup: (0 <= tup[0] < count_rows) and (0 <= tup[1] < count_cols)

    for i_row1, row1 in enumerate(input):
        for i_col1, value1 in enumerate(row1):
            if value1 != TREE:
                continue

            # this is a potential top left of the square
            tl = (i_row1, i_col1)
            row_tl, col_tl = tl

            for i_row2, row2 in enumerate(input):
                is_above_row1 = i_row2 < i_row1
                if is_above_row1:
                    continue
                for i_col2, value2 in enumerate(row2):
                    is_left_of_col1 = i_col2 < i_col1
                    if is_left_of_col1:
                        continue

                    tr = (i_row2, i_col2)
                    row_tr, col_tr = tr

                    if tl == tr:
                        continue
                    if value2 != TREE:
                        continue

                    # get the vector from tl->tr
                    tl_to_tr = (row_tr - row_tl, col_tr - col_tl)

                    # if there's no change in cols, that means that the top right corner
                    # as we're considering it here is directly under the top left corner.
                    # which makes no sense. it's still a valid arrangement of corners, but
                    # not with those names, if that makes sense. so we should skip this
                    # square and let it be found again but with our tl and tr being its tr
                    # and br
                    if tl_to_tr[1] == 0:
                        continue

                    # rotate tl->tr 90 degrees clockwise to get tl->bl
                    tl_to_bl = (tl_to_tr[1], -tl_to_tr[0])

                    # add tl->bl to tl to find bl
                    bl = (row_tl + tl_to_bl[0], col_tl + tl_to_bl[1])
                    row_bl, col_bl = bl

                    # add tl->tr to bl to get br
                    br = (row_bl + tl_to_tr[0], col_bl + tl_to_tr[1])
                    row_br, col_br = br

                    # ensure that bl and br are actually in the map;
                    # negative indices in python still yield values as they wrap around
                    # from the end of the list
                    if not (in_bounds(bl) and in_bounds(br)):
                        continue

                    value_bl = input[row_bl][col_bl]
                    value_br = input[row_br][col_br]

                    if value_bl == value_br == TREE:
                        count_squares += 1

                        dprint("square", count_squares)
                        dprint(tl, tr, "\t", tl_to_tr)
                        dprint(bl, br)

    return count_squares


def main():
    utils.handle(part1)  # 327  (0.009974002838134766 seconds)
    utils.handle(part2)  # 1242 (1.136502981185913 seconds)


if __name__ == "__main__":
    main()
