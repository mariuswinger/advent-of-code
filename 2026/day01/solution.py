from collections import defaultdict

import numpy as np

from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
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
        return int(np.prod(collapsed_count[-3:]))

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
        return int(np.prod(collapsed_count[:3]))
