from day07.utils.depth_first_search import DepthFirstSearch
from day07.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day07.utils.instruction import (
    BetweenCoordinateInstruction,
    CoordinateInstruction,
    Instruction,
    RelativeCoordinateInstruction,
)

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(start_key="SHOVEL")
    input_arguments_b: InputArgumentsB = InputArgumentsB(start_key="SHOVEL")

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a="10185,13797"),
    ]

    directions: dict[str, Instruction]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        directions = {}
        for line in self.raw_data:
            location, instruction = line.split(" is ")
            match instruction:
                case instruction if "at " in instruction:
                    coordinates = tuple(map(int, instruction.lstrip("at ").split(",")))
                    if len(coordinates) != 2:
                        raise ValueError("invalid coordinates")
                    directions[location] = CoordinateInstruction(coordinates=(coordinates[0], coordinates[1]))
                case instruction if "between " in instruction:
                    locations = instruction.lstrip("between ").split(" and ")
                    if len(locations) != 2:
                        raise ValueError("invalid locations")
                    directions[location] = BetweenCoordinateInstruction(
                        location_1=locations[0], location_2=locations[1]
                    )
                case instruction if "from " in instruction:
                    offset_string, relative_location = instruction.split(" from ")
                    offsets = tuple(map(int, offset_string.split(",")))
                    if len(offsets) != 2:
                        raise ValueError("invalid offsets")
                    directions[location] = RelativeCoordinateInstruction(
                        location=relative_location, offset=(offsets[0], offsets[1])
                    )
                case _:
                    raise ValueError("unknown instruction")
        self.directions = directions

    def part_a(self) -> str:
        """Solve part a."""
        dfs = DepthFirstSearch(directions=self.directions)
        dfs.run(start=self.input_arguments_a.start_key)
        return ",".join(map(str, dfs.coordinates[self.input_arguments_a.start_key]))

    def part_b(self) -> int:
        """Solve part b."""
        # 'SCPTNS is between X and HSGQ'
        return 0
