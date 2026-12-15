import numpy as np
from day09.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day09.utils.mainboard import Mainboard

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    """AoC 2026, day 9: https://adventofcode.com/2026/day/9"""

    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA()
    input_arguments_b: InputArgumentsB = InputArgumentsB()

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a=290521),
        Sample(input_file_name="sample_input_2.txt", expected_answer_a=50104),
        Sample(input_file_name="sample_input_3.txt", expected_answer_a=1853455),
    ]

    mainboard: Mainboard

    def _parse_input(self):
        """Parse input from self.raw_data."""
        self.mainboard = Mainboard.create([[c for c in line] for line in self.raw_data])

    def part_a(self) -> int:
        """Solve part a."""
        current = self.mainboard
        update_count = 1
        while update_count > 0:
            updated = current.fill_in_traces()
            update_count = np.sum(updated.values != current.values)
            current = updated

        total_print_time = current.get_total_print_time(
            row_multiplier=self.input_arguments_a.row_multiplier,
            column_multiplier=self.input_arguments_a.column_multiplier,
        )
        return total_print_time

    def part_b(self) -> int:
        """Solve part b."""
        return 0
