from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]
    # expected answers from sample inputs
    sample_input_answer_dict = {
        # "sample_input.txt": {Part.A: None, Part.B: None},
    }

    def _parse_input(self):
        """Parse input from self.raw_data."""

    def part_a(self) -> int:
        """Solve part a."""
        return 0

    def part_b(self) -> int:
        """Solve part b."""
        return 0
