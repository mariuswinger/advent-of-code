from collections.abc import Sequence

from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject
from cli.utils.part import Part
from cli.utils.testing import Sample


class TestCommand(CommandBase):
    day: Day
    part: Part | None
    _file_name_truncation_length: int

    def __init__(
        self,
        context: ContextObject,
        day: Day,
        part: Part | None = None,
        file_name_truncation_length: int = 32,
    ):
        super().__init__(context=context)
        self.day = day
        self.part = part
        self._file_name_truncation_length = file_name_truncation_length

    def run(self) -> None:
        """Run the solution on each sample input and compare with the expected answers."""
        part_text = f", part {self.part}" if self.part else ""
        print(f"AoC-{self.year}, day {self.day}{part_text}: testing sample inputs")
        samples = self._get_samples(part=self.part)
        if len(samples) == 0:
            raise ValueError(f"no samples defined for day {self.day}{part_text}")

        failure_count = 0
        print(f"{'file name'.ljust(self._file_name_truncation_length)}{' part  '}")
        for sample in samples:
            file_label = f"{sample.input_file_stem} ".ljust(self._file_name_truncation_length, ".")
            test_part_text = "" if self.part else f"part {sample.part}"
            if len(file_label) > self._file_name_truncation_length:
                file_label = file_label[: self._file_name_truncation_length]

            if sample.expected_answer is None:
                print(f"{file_label} {test_part_text} [yellow]- skipped, no expected answer[/yellow]")
                continue

            solution_instance = self.get_solution_instance(day=self.day, input_file_name=sample.input_file_name)
            if sample.arguments is not None:
                attribute_name = f"input_arguments_{sample.part.name.lower()}"
                setattr(solution_instance, attribute_name, sample.arguments)

            answer = solution_instance.solve(sample.part)
            if answer == sample.expected_answer:
                print(f"{file_label} {test_part_text} [green]✓[/green]")
            else:
                print(f"{file_label} {test_part_text} [red]✗ got {answer}, expected {sample.expected_answer}[/red]")
                failure_count += 1

        if failure_count > 0:
            raise ValueError(f"{failure_count} sample check(s) failed")
        print("[green]all sample checks passed[/green]")

    def _get_samples(self, part: Part | None = None) -> Sequence[Sample]:
        """Return the `samples` declared on the day's Solution class."""
        solution_class = self.get_solution_class(self.day)
        samples = getattr(solution_class, "samples", ())
        return [sample for sample in samples if part is None or sample.part == part]
