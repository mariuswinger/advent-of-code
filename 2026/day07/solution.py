import sympy as sp
from day07.utils.depth_first_search import DepthFirstSearch
from day07.utils.input_arguments import InputArgumentsA, InputArgumentsB
from day07.utils.instruction import (
    BetweenCoordinateInstruction,
    CoordinateInstruction,
    Instructions,
    RelativeCoordinateInstruction,
)
from day07.utils.solve_linear_system import (
    get_equations,
    get_symbols,
    solve_from_tuple_list_of_equations,
)

from utilities.solution.solution_abstract import SolutionAbstract
from utilities.solution.test_sample import Sample


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(start_key="SHOVEL")
    input_arguments_b: InputArgumentsB = InputArgumentsB(start_key="SHOVEL", shovel_location="X")

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", expected_answer_a="10185,13797"),
    ]

    instructions: Instructions

    def _parse_input(self):
        """Parse input from self.raw_data."""
        instructions = Instructions()
        for line in self.raw_data:
            location, instruction = line.split(" is ")
            instructions.location_indices.add(location=location)
            match instruction:
                case instruction if "at " in instruction:
                    coordinates = tuple(map(int, instruction.lstrip("at ").split(",")))
                    if len(coordinates) != 2:
                        raise ValueError("invalid coordinates")
                    instruction = CoordinateInstruction(coordinates=(coordinates[0], coordinates[1]))
                    instructions.add(location=location, instruction=instruction)
                case instruction if "from " in instruction:
                    offset_string, relative_location = instruction.split(" from ")
                    offsets = tuple(map(int, offset_string.split(",")))
                    if len(offsets) != 2:
                        raise ValueError("invalid offsets")
                    instruction = RelativeCoordinateInstruction(location=relative_location, offset=offsets)
                    instructions.add(location=location, instruction=instruction)
                case instruction if "between " in instruction:
                    locations = instruction.lstrip("between ").split(" and ")
                    if len(locations) != 2:
                        raise ValueError("invalid locations")
                    location_1, location_2 = locations
                    instruction = BetweenCoordinateInstruction(location_1=location_1, location_2=location_2)
                    instructions.add(location=location, instruction=instruction)
                case _:
                    raise ValueError("unknown instruction")

        self.instructions = instructions

    def part_a(self) -> str:
        """Solve part a."""
        dfs = DepthFirstSearch(instructions=self.instructions.to_dict())
        dfs.run(start=self.input_arguments_a.start_key)
        return ",".join(map(str, dfs.coordinates[self.input_arguments_a.start_key]))

    def part_b(self) -> str:
        """Solve part b."""
        location_symbols = get_symbols(self.instructions)
        equations = get_equations(self.instructions)
        solution = solve_from_tuple_list_of_equations(equations=equations, symbols=location_symbols)

        shovel_location_symbol = location_symbols[self.instructions.get_index(self.input_arguments_b.shovel_location)]
        start_key_solution_x, start_key_solution_y = solution[shovel_location_symbol]
        if not (isinstance(start_key_solution_x, sp.Integer) and isinstance(start_key_solution_y, sp.Integer)):
            raise ValueError("non integer solution")
        return ",".join(map(str, map(int, (start_key_solution_x, start_key_solution_y))))
