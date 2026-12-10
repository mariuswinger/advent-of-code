from dataclasses import dataclass

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    # foo: str
    pass


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    pass
