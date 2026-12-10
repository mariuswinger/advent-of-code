from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    max_button_presses: int


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    max_display_digits: int
