from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    pass


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    correct_coordinate_map: dict[int, tuple[int, int]]
    desired_light_id: int
