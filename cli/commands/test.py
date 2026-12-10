from collections.abc import Sequence

from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject
from utilities.solution.part import Part
from utilities.solution.test_sample import Sample


class TestCommand(CommandBase):
    day: Day
    part: Part | None
    input_file_name: str | None
    _file_name_truncation_length: int

    def __init__(
        self,
        context: ContextObject,
        day: Day,
        part: Part | None = None,
        input_file_name: str | None = None,
        file_name_truncation_length: int = 32,
    ):
        super().__init__(context=context)
        self.day = day
        self.part = part
        self.input_file_name = input_file_name
        self._file_name_truncation_length = file_name_truncation_length

    def run(self) -> None:
        """Run the solution on each sample input and compare with the expected answers."""
        part_text = f", part {self.part}" if self.part else ""
        print(f"AoC-{self.year}, day {self.day}{part_text}: testing sample inputs")
        samples = self._get_samples(file_name_filter=self.input_file_name)
        if len(samples) == 0:
            raise ValueError(f"no samples defined for day {self.day}{part_text}")

        failure_count = 0
        print(f"{'file name'.ljust(self._file_name_truncation_length)}{' part  '}")
        for sample in samples:
            failure_count += self._test_sample(sample)

        if failure_count > 0:
            raise ValueError(f"{failure_count} sample check(s) failed")
        print("[green]all sample checks passed[/green]")

    def _test_sample(self, sample: Sample) -> int:
        file_label = sample.get_name_label(truncation_length=self._file_name_truncation_length)
        if sample.has_no_expected_answers:
            print(f"{file_label} [yellow]- skipped, no expected answer[/yellow]")
            return 0

        failure_count = 0
        solution_instance = self.get_solution_instance(day=self.day, input_file_name=sample.input_file_name)
        parts_to_test = (Part.A, Part.B) if self.part is None else (self.part,)
        for part in parts_to_test:
            expected_answer = sample.get_expected_answer(part)
            if expected_answer is None:
                continue

            input_arguments = sample.get_input_arguments(part)
            if input_arguments is not None:
                attribute_name = f"input_arguments_{part.name.lower()}"
                setattr(solution_instance, attribute_name, input_arguments)

            answer = solution_instance.solve(part)
            if answer == expected_answer:
                print(f"{file_label} part {part} [green]✓[/green]")
            else:
                print(f"{file_label} part {part} [red]✗ got {answer}, expected {expected_answer}[/red]")
                failure_count += 1
        return failure_count

    def _get_samples(self, file_name_filter: str | None = None) -> Sequence[Sample]:
        """Return the `samples` declared on the day's Solution class."""
        solution_class = self.get_solution_class(self.day)
        samples: Sequence[Sample] = getattr(solution_class, "samples", ())
        for sample in samples:
            self._encrypt_sample_file(sample)
        if file_name_filter is None:
            return samples
        return [sample for sample in samples if sample.input_file_name == file_name_filter]

    def _encrypt_sample_file(self, sample: Sample) -> None:
        """Create an encrypted copy of any sample file that doesn't have one yet."""
        sample_file_path = self.get_input_file_path(day=self.day, input_file_name=sample.input_file_name)
        encrypted_file_path = sample_file_path.with_name(f"{sample_file_path.name}.ENCRYPTED")
        if sample_file_path.exists() and not encrypted_file_path.exists():
            print(f"encrypting '{sample.input_file_name}' ...")
            self.crypt_file_repository.encrypt_file(file_path=sample_file_path)
