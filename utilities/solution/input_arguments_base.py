from dataclasses import dataclass


@dataclass(frozen=True)
class InputArgumentsBase:
    """Base class for additional puzzle input arguments that are not part of the input file."""
