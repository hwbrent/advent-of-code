import os
import sys
from typing import Any
from pprint import PrettyPrinter

pp = PrettyPrinter(indent=4)

# Enable imports from advent-of-code/utils.py
root = os.path.abspath(os.path.join(__file__, os.pardir, os.pardir, os.pardir))
sys.path.append(root)

import utils

# Problem URL: https://adventofcode.com/2026/day/2
# Input URL:   https://adventofcode.com/2026/day/2/input


Input = list[str]


DEBUG = False


WAYPOINTS = "roygbv"
LEN_WAYPOINTS = len(WAYPOINTS)


def dprint(*args, **kwargs):
    """Debug print"""
    if DEBUG:
        print(*args, **kwargs)


def do_travel(distance_travelled: int, instruction: str) -> int:
    """
    Travel until `instruction` and return new `distance_travelled`
    """
    while True:
        distance_travelled += 1

        i_current_waypoint = distance_travelled % LEN_WAYPOINTS
        current_waypoint = WAYPOINTS[i_current_waypoint]
        if current_waypoint == instruction:
            return distance_travelled


def parse_raw_input(input: str) -> Input:
    # part 1:
    # input = "obbvb"
    # part 2:
    # input = "rybryb"

    # needs to be list to support assignment in part 2
    return [s for s in input.strip()]


def part1(input: Input) -> int:
    global DEBUG
    DEBUG = False

    dprint(input)

    # tells us how far travelled; also tells us current waypoint via modulo
    distance_travelled = 0

    for instruction in input:

        dprint("instruction", instruction)

        dprint("before:")
        dprint("distance_travelled", distance_travelled)
        dprint(
            "WAYPOINTS[i_current_waypoint]",
            WAYPOINTS[distance_travelled % LEN_WAYPOINTS],
        )

        distance_travelled = do_travel(distance_travelled, instruction)

        dprint("after:")
        dprint("distance_travelled", distance_travelled)
        dprint(
            "WAYPOINTS[i_current_waypoint]",
            WAYPOINTS[distance_travelled % LEN_WAYPOINTS],
        )
        dprint()
        dprint()

    return distance_travelled


def part2(input: Input) -> int:
    global DEBUG
    DEBUG = False

    input_before = [*input]

    distance_travelled = 0

    for i_instruction, instruction in enumerate(input):

        # before actually travelling:
        # find the next furthest-away waypoint from where we currently are in the remaining
        # list of instructions
        remaining_instructions = input[i_instruction + 1 :]

        dprint("remaining_instructions before", remaining_instructions)

        i_current_waypoint = distance_travelled % LEN_WAYPOINTS
        current_waypoint = WAYPOINTS[i_current_waypoint]

        # from the current waypoint, iterate backwards over the list of waypoints (wrapping)
        # to try to find the furthest from us currently.
        count = 0
        while count < LEN_WAYPOINTS:
            # the index within 'WAYPOINTS', not 'input'
            i_next_furthest_waypoint = (i_current_waypoint - count) % LEN_WAYPOINTS
            next_furthest_waypoint = WAYPOINTS[i_next_furthest_waypoint]

            if next_furthest_waypoint in remaining_instructions:
                # the index within 'input', not 'WAYPOINTS'
                j_next_furthest_waypoint = input.index(
                    next_furthest_waypoint, i_instruction
                )

                # swap the furthest instruction with the current instruction
                input[i_instruction] = next_furthest_waypoint
                input[j_next_furthest_waypoint] = instruction

                # use this as the next instruction to go to
                instruction = next_furthest_waypoint
                break

            count += 1

        dprint("remaining_instructions after", input[i_instruction + 1 :])

        dprint("current_waypoint", current_waypoint)
        dprint("instruction (furthest)", instruction)

        distance_travelled = do_travel(distance_travelled, instruction)

        dprint()

    dprint("Instructions before:", "".join(input_before))
    dprint("Instructions after: ", "".join(input))

    return distance_travelled


def main():
    utils.handle(part1)  # 3701 (0.0010211467742919922 seconds)
    utils.handle(part2)  # 6091 (0.01077127456665039 seconds)


if __name__ == "__main__":
    main()
