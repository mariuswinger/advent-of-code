from day08.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day08.utils.password import PasswordGenerator, PasswordSeed

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    """AoC 2026, day 8: https://adventofcode.com/2026/day/8"""

    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(start_offset=0)
    input_arguments_b: InputArgumentsB = InputArgumentsB(start_offset=100000000000000)

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a="dceacbed", expected_answer_b="edebcaac"),
    ]

    password_seed: PasswordSeed

    def _parse_input(self):
        """Parse input from self.raw_data."""
        password_seed = PasswordSeed(
            seed=self.raw_data[0].split(": ")[1],
            start=int(self.raw_data[1].split(": ")[1]),
            length=int(self.raw_data[2].split(": ")[1]),
        )
        self.password_seed = password_seed

    def part_a(self) -> str:
        """Solve part a."""
        password_generator = PasswordGenerator(seed=self.password_seed)
        return password_generator.generate_password()

    def part_b(self) -> str:
        """Solve part b."""
        updated_password_seed = PasswordSeed(
            seed=self.password_seed.seed,
            start=self.input_arguments_b.start_offset + self.password_seed.start,
            length=self.password_seed.length,
        )
        password_generator = PasswordGenerator(seed=updated_password_seed)
        # inds = list(updated_password_seed.password_indices)
        # print(updated_password_seed.get_character(index=inds[0]))
        # return ""
        return password_generator.generate_password()
