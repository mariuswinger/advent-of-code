from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    row_multiplier: int = 1
    column_multiplier: int = 1000


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    pass
