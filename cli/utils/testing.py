from functools import cached_property
from pathlib import Path

from cli.utils.part import Part

SampleInputAnswerDict = dict[str, dict[Part, int | str | None]]


class TestData:
    entries: dict[Path, dict[Part, int | str | None]]

    def __init__(self, sample_input_answer_dict: SampleInputAnswerDict, solution_dir_path: Path) -> None:
        if not sample_input_answer_dict:
            raise ValueError("no samples defined, add them to `sample_input_answer_dict` in solution.py")
        entries = {}
        for input_file_name, answers in sample_input_answer_dict.items():
            sample_file = solution_dir_path / input_file_name
            if not sample_file.exists():
                raise ValueError(f"file '{sample_file}' does not exist")

            for part in answers.keys():
                if part not in Part:
                    raise ValueError(f"invalid part '{part}' for '{input_file_name}', expected 'Part.A' or 'Part.B'")
            entries[sample_file] = answers
        self.entries = entries

    @cached_property
    def max_file_name_length(self) -> int:
        """Return max length of file names."""
        return max(len(file.name) for file in self.entries)
