from functools import reduce

from day10.utils.a_star import AStarNDim
from day10.utils.dijkstra import Dijkstra
from day10.utils.heuristic_function import max_distance_from_goal
from day10.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day10.utils.region_map import RegionMap
from rich.progress import track

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    """AoC 2026, day 10: https://adventofcode.com/2026/day/10"""

    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA()
    input_arguments_b: InputArgumentsB = InputArgumentsB()

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a=48384, expected_answer_b=11424),
    ]

    region_maps: list[RegionMap]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        raw_data = self.raw_data
        if self.raw_data[-1] != "":
            raw_data = self.raw_data + [""]

        self.region_maps = []
        current_map = []
        for line in raw_data:
            if line != "":
                current_map.append([c for c in line])
                continue
            self.region_maps.append(RegionMap.create(current_map))
            current_map = []

    def part_a(self) -> int:
        """Solve part a.

        Note: Robots are isolated
        """
        region_map_instruction_count = []
        region_map_graphs = (region_map.get_path_connected_graphs() for region_map in self.region_maps)
        for graphs in region_map_graphs:
            instruction_count = 0
            for graph, start_index, stop_index in graphs:
                dijkstra = Dijkstra(graph=graph, start_index=start_index)
                instruction_count += dijkstra.get_shortest_distance_to_stop(stop_index=stop_index)
            region_map_instruction_count.append(instruction_count)

        return reduce(lambda x, y: x * y, region_map_instruction_count)

    def part_b(self) -> int:
        """Solve part b."""
        region_map_instruction_count = []
        region_map_graphs = (region_map.get_path_connected_graphs() for region_map in self.region_maps)
        for graph_tuple in track(region_map_graphs, description="Solving maps "):
            distances_from_shelter = tuple(
                [Dijkstra(graph=graph, start_index=stop_index).run() for graph, _, stop_index in graph_tuple]
            )

            a_star_nd = AStarNDim(
                graphs=tuple(x[0] for x in graph_tuple),
                start_index=tuple(x[1] for x in graph_tuple),
                stop_index=tuple(x[2] for x in graph_tuple),
            )
            region_map_instruction_count.append(
                a_star_nd.run(heuristic=max_distance_from_goal(distances_from_goal=distances_from_shelter))
            )

        return reduce(lambda x, y: x * y, region_map_instruction_count)
