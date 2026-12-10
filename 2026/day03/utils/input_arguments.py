from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    min_square_side_length: int


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    pass
