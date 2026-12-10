from collections import defaultdict
from itertools import pairwise

from day02.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day02.utils.waypoint import WaypointOrder, get_distance_array

from cli.utils.part import Part
from cli.utils.testing import Sample
from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(starting_waypoint=WaypointOrder.RED)
    input_arguments_b: InputArgumentsB = InputArgumentsB(starting_waypoint=WaypointOrder.RED)

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", part=Part.A, expected_answer=23),
        Sample(input_file_name="sample_input.txt", part=Part.B, expected_answer=103),
    ]

    program: list[WaypointOrder]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        program = []
        for char in self.raw_data[0]:
            program.append(WaypointOrder.from_character(char))
        self.program = program

    def part_a(self) -> int:
        """Solve part a."""
        program = [self.input_arguments_a.starting_waypoint, *self.program]
        distance_array = get_distance_array()
        travel_distance = 0
        for start, stop in pairwise(program):
            travel_distance += distance_array[start.value, stop.value]
        return travel_distance

    def part_b(self) -> int:
        """Solve part b."""
        program = [self.input_arguments_a.starting_waypoint, *self.program]
        current = program[0]
        waypoint_count = defaultdict(int)
        for w in self.program:
            waypoint_count[w] += 1
        available_waypoints = list(waypoint_count.keys())

        distance_array = get_distance_array()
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
