from day08.utils.input_arguments import InputArgumentsA, InputArgumentsB

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    """AoC 2026, day 8: https://adventofcode.com/2026/day/8"""

    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA()
    input_arguments_b: InputArgumentsB = InputArgumentsB()

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a=None),
    ]

    def _parse_input(self):
        """Parse input from self.raw_data."""

    def part_a(self) -> int:
        """Solve part a."""
        return 0

    def part_b(self) -> int:
        """Solve part b."""
        return 0
