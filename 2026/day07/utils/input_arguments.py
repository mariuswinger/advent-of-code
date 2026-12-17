from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    start_key: str


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    shovel_location: str
