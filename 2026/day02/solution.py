from collections import defaultdict
from enum import IntEnum
from itertools import pairwise

import numpy as np

from utilities.solution_abstract import SolutionAbstract


class WaypointOrder(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5


_RED_DISTANCES = np.array([6, 1, 2, 3, 4, 5])
distance_array = np.array(
    [
        _RED_DISTANCES,
        np.roll(_RED_DISTANCES, 1),
        np.roll(_RED_DISTANCES, 2),
        np.roll(_RED_DISTANCES, 3),
        np.roll(_RED_DISTANCES, 4),
        np.roll(_RED_DISTANCES, 5),
    ]
)


def _waypoint_order_from_char(char: str) -> WaypointOrder:
    match char:
        case "r":
            return WaypointOrder.RED
        case "o":
            return WaypointOrder.ORANGE
        case "y":
            return WaypointOrder.YELLOW
        case "g":
            return WaypointOrder.GREEN
        case "b":
            return WaypointOrder.BLUE
        case "v":
            return WaypointOrder.VIOLET
        case _:
            raise ValueError("invalid character")


class Solution(SolutionAbstract):
    program: list[WaypointOrder]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        program = [WaypointOrder.RED]
        for c in self.raw_data[0]:
            program.append(_waypoint_order_from_char(c))
        self.program = program

    def part_a(self) -> int:
        """Solve part a."""
        travel_distance = 0
        for start, stop in pairwise(self.program):
            travel_distance += distance_array[start.value, stop.value]
        return travel_distance

    def part_b(self) -> int:
        """Solve part b."""
        current = self.program[0]
        waypoint_count = defaultdict(int)
        for w in self.program[1:]:
            waypoint_count[w] += 1
        available_waypoints = list(waypoint_count.keys())

        total_distance = 0
        while available_waypoints:
            greatest_distance = 0
            selected = None
            for next in available_waypoints:
                distance = distance_array[current.value, next.value]
                if distance > greatest_distance:
                    greatest_distance = distance
                    selected = next

            if selected is None:
                raise ValueError
            available_waypoints.remove(selected)
            total_distance += greatest_distance + 6 * (waypoint_count[selected] - 1)
            current = selected

        return total_distance
