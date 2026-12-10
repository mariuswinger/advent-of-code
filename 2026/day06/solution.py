import numpy as np
from day06.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day06.utils.light_grid import Edges, LightGrid

from cli.utils.part import Part
from cli.utils.testing import Sample
from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA()
    input_arguments_b: InputArgumentsB = InputArgumentsB(
        correct_coordinate_map={
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        },
        desired_light_id=2026,
    )

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", part=Part.A, expected_answer=6),
        Sample(
            input_file_name="sample_input.txt",
            part=Part.B,
            expected_answer="12,22",
            arguments=InputArgumentsB(
                correct_coordinate_map={
                    1: (11, 20),
                    2: (10, 22),
                    3: (12, 20),
                },
                desired_light_id=7,
            ),
        ),
        Sample(input_file_name="sample_input_2.txt", part=Part.A, expected_answer=13),
        Sample(
            input_file_name="sample_input_2.txt",
            part=Part.B,
            expected_answer="10,14",
            arguments=InputArgumentsB(
                correct_coordinate_map={
                    1: (7, 15),
                    2: (11, 16),
                    3: (10, 17),
                },
                desired_light_id=12,
            ),
        ),
    ]

    grid: LightGrid

    def _parse_input(self):
        """Parse input from self.raw_data."""
        connections: dict[int, Edges] = {}
        for line in self.raw_data:
            split_line = line.split("-")
            light_id = int(split_line[0])
            connected_ids = set([int(x) for x in split_line[-1].split(",")])
            if light_id in connections:
                connections[light_id].add_edge(*connected_ids)
            else:
                connections[light_id] = Edges(edges=connected_ids)
            for connected_id in connected_ids:
                if connected_id in connections:
                    connections[connected_id].add_edge(light_id)
                else:
                    connections[connected_id] = Edges(edges=set({light_id}))
        self.grid = LightGrid(edge_map=connections)

    def part_a(self) -> int:
        """Solve part a.

        NOTE: grid is square
        NOTE: no diagonal connections, all orthogonal connections are connected
        NOTE: ids not sequential
        """
        grid = self.grid.to_numpy_array()
        middle_index = self.grid.side_length // 2
        return grid[middle_index, middle_index]

    def part_b(self) -> str:
        """Solve part b.

        NOTE: assumes (row, col), row increasing DOWN, col increasing RIGHT
        NOTE: origin may be offset
        """
        input_arguments = self.input_arguments_b
        if not self.input_arguments_b.desired_light_id in self.grid.edge_map:
            raise ValueError("desired light id not in map")
        correct_coordinates = np.array(
            [
                input_arguments.correct_coordinate_map[1],
                input_arguments.correct_coordinate_map[2],
                input_arguments.correct_coordinate_map[3],
            ]
        )
        correct_diff = np.diff(correct_coordinates, axis=0)

        grid = self.grid.to_numpy_array()
        coordinates = np.array([np.hstack(np.where(grid == i)) for i in self.input_arguments_b.correct_coordinate_map])
        if np.array_equal(np.abs(correct_diff[:, 0]), np.abs(np.diff(coordinates, axis=0)[:, 1])):
            # transposed
            grid = grid.T
            coordinates = np.array([np.hstack(np.where(grid == i)) for i in input_arguments.correct_coordinate_map])
        if np.array_equal(correct_diff[:, 0], -np.diff(coordinates, axis=0)[:, 0]):
            # axis 0 flipped
            grid = np.flip(grid.copy(), axis=0)
            coordinates = np.array([np.hstack(np.where(grid == i)) for i in input_arguments.correct_coordinate_map])
        if np.array_equal(correct_diff[:, 1], -np.diff(coordinates, axis=0)[:, 1]):
            # axis 1 flipped
            grid = np.flip(grid.copy(), axis=1)
            coordinates = np.array([np.hstack(np.where(grid == i)) for i in input_arguments.correct_coordinate_map])

        offsets = correct_coordinates[0] - coordinates[0]
        desired_coordinates = offsets + np.hstack(np.where(grid == input_arguments.desired_light_id))
        return ",".join(map(str, desired_coordinates))
