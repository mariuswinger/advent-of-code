from collections import defaultdict

import numpy as np
from day01.utils.input_arguments import InputArgumentsA, InputArgumentsB

from cli.utils.part import Part
from cli.utils.testing import Sample
from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(count=3)
    input_arguments_b: InputArgumentsB = InputArgumentsB(count=3)

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", part=Part.A, expected_answer=None),
    ]

    id_list: list[int]

    def _parse_input(self) -> None:
        """Parse input from self.raw_data."""
        self.id_list = [int(line) for line in self.raw_data]

    def part_a(self) -> int:
        """Solve part a."""
        if len(self.raw_data) < 3:
            raise ValueError("not possible to solve")
        id_map = defaultdict(int)
        for i in self.id_list:
            id_map[i] += 1
        id_counts = list(set(id_map.values()))
        id_count = {count: [] for count in id_counts}
        for i, count in id_map.items():
            id_count[count].append(i)
        collapsed_count = []
        for count, ids in id_count.items():
            collapsed_count.extend(ids)
        return int(np.prod(collapsed_count[-self.input_arguments_a.count :]))

    def part_b(self) -> int:
        """Solve part b."""
        if len(self.raw_data) < 3:
            raise ValueError("not possible to solve")
        id_map = defaultdict(int)
        for i in self.id_list:
            id_map[i] += 1
        id_counts = list(set(id_map.values()))
        id_count = {count: [] for count in id_counts}
        for i, count in id_map.items():
            id_count[count].append(i)
        collapsed_count = []
        for count, ids in id_count.items():
            collapsed_count.extend(ids)
        return int(np.prod(collapsed_count[: self.input_arguments_b.count]))
