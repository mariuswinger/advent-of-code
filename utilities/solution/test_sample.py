from dataclasses import dataclass
from pathlib import Path

from utilities.solution.input_arguments_base import InputArgumentsBase
from utilities.solution.part import Part


@dataclass(frozen=True)
class Sample:
    input_file_name: str
    expected_answer_a: int | str | None = None
    expected_answer_b: int | str | None = None
    input_arguments_a: InputArgumentsBase | None = None
    input_arguments_b: InputArgumentsBase | None = None

    @property
    def input_file_stem(self) -> str:
        """Return stem of input file name."""
        return Path(self.input_file_name).stem

    @property
    def has_no_expected_answers(self) -> bool:
        """Return True if neither a or b has an expected answer."""
        return self.expected_answer_a is None and self.expected_answer_b is None

    def get_name_label(self, truncation_length: int) -> str:
        """Get file name label."""
        return f"{self.input_file_stem} ".ljust(truncation_length, ".")[:truncation_length]

    def get_expected_answer(self, part: Part) -> int | str | None:
        """Return expected answer for given part."""
        if part == Part.A:
            return self.expected_answer_a
        return self.expected_answer_b

    def get_input_arguments(self, part: Part) -> InputArgumentsBase | None:
        """Return input arguments for given part."""
        if part == Part.A:
            return self.input_arguments_a
        return self.input_arguments_b
