import numpy as np
from day03.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day03.utils.tree_index import TreeIndex
from day03.utils.tree_map import TreeMap

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(min_square_side_length=2)
    input_arguments_b: InputArgumentsB = InputArgumentsB(min_square_side_length=2)

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a=1, expected_answer_b=1),
        Sample(input_file_name="sample_input_2.txt", expected_answer_a=1, expected_answer_b=1),
        Sample(input_file_name="sample_input_3.txt", expected_answer_a=1, expected_answer_b=1),
        Sample(input_file_name="sample_input_4.txt", expected_answer_a=1),
        Sample(input_file_name="sample_input_5.txt", expected_answer_a=2, expected_answer_b=2),
        Sample(input_file_name="sample_input_6.txt", expected_answer_a=2, expected_answer_b=2),
        Sample(input_file_name="sample_input_7.txt", expected_answer_a=2, expected_answer_b=4),
        Sample(input_file_name="sample_input_8.txt", expected_answer_a=2, expected_answer_b=3),
        Sample(input_file_name="sample_input_9.txt", expected_answer_a=5, expected_answer_b=6),
        Sample(input_file_name="sample_input_10.txt", expected_answer_a=30),
        Sample(input_file_name="sample_input_11.txt", expected_answer_a=0, expected_answer_b=1),
        Sample(input_file_name="sample_input_12.txt", expected_answer_a=0, expected_answer_b=1),
        Sample(input_file_name="sample_input_13.txt", expected_answer_a=0, expected_answer_b=1),
        Sample(input_file_name="sample_input_14.txt", expected_answer_a=5, expected_answer_b=6),
        Sample(input_file_name="sample_input_15.txt", expected_answer_a=0, expected_answer_b=6),
        Sample(input_file_name="sample_input_16.txt", expected_answer_b=5),
        Sample(input_file_name="sample_input_17.txt", expected_answer_b=196),
    ]

    map: TreeMap

    def _parse_input(self):
        """Parse input from self.raw_data."""
        map_l = []
        for row in self.raw_data:
            map_l.append([c for c in row])
        self.map = TreeMap.create(map_l)

    def part_a(self) -> int:
        """Solve part a."""
        # approach: find next candidate corner from array of trees
        tree_indices = np.stack(np.where(self.map.is_tree), axis=-1)

        square_count = 0
        for tree_index in tree_indices:
            start_corner = TreeIndex(*tree_index)
            # can we fit any squares from the start_corner?
            if not self.map.is_square_inside_map(
                corner_1=start_corner, square_size=self.input_arguments_a.min_square_side_length
            ):
                continue

            # search for possible second corners along columns for starting row:
            corner_2_offsets = np.where(self.map.is_tree[start_corner.x, start_corner.y + 1 :])[0].astype(int) + 1
            for square_side_length in corner_2_offsets:
                if not self.map.is_tree_in_map(TreeIndex(x=start_corner.x + square_side_length, y=start_corner.y)):
                    continue
                if not self.map.is_tree_in_map(
                    TreeIndex(x=start_corner.x + square_side_length, y=start_corner.y + square_side_length)
                ):
                    continue
                square_count += 1

        return square_count

    def part_b(self) -> int:
        """Solve part b."""
        # approach: find next candidate corner from array of trees
        tree_indices = np.stack(np.where(self.map.is_tree), axis=-1)

        square_count = 0
        for tree_index in tree_indices:
            start_corner = TreeIndex(*tree_index)
            # can we fit any squares from the start_corner?
            if not self.map.is_square_inside_map(
                corner_1=start_corner, square_size=self.input_arguments_b.min_square_side_length
            ):
                continue

            # search for potential second corners
            # search space is all columns after current and all rows below and including current
            corner_2_offsets = np.stack(
                np.where(self.map.is_tree[start_corner.x :, start_corner.y + 1 :]), axis=-1
            ).astype(int)
            corner_2_offsets[:, 1] += 1
            for row_offset, column_offset in corner_2_offsets:
                corner_2 = TreeIndex(x=start_corner.x + row_offset, y=start_corner.y + column_offset)
                if not self.map.is_tree_in_map(corner_2):
                    continue
                corner_3 = TreeIndex(x=corner_2.x + column_offset, y=corner_2.y - row_offset)
                if not self.map.is_tree_in_map(corner_3):
                    continue
                corner_4 = TreeIndex(x=corner_3.x - row_offset, y=corner_3.y - column_offset)
                if not self.map.is_tree_in_map(corner_4):
                    continue
                square_count += 1
        return square_count
