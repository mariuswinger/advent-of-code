from dataclasses import dataclass
from pathlib import Path

from cli.utils.part import Part
from utilities.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class Sample:
    input_file_name: str
    part: Part
    expected_answer: int | str | None = None
    arguments: InputArgumentsBase | None = None

    @property
    def input_file_stem(self) -> str:
        """Return stem of input file name."""
        return Path(self.input_file_name).stem
