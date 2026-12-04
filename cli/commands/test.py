from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject
from cli.utils.part import Part
from cli.utils.testing import SampleInputAnswerDict, TestData


class TestCommand(CommandBase):
    day: Day
    part: Part | None

    def __init__(self, context: ContextObject, day: Day, part: Part | None = None):
        super().__init__(context=context)
        self.day = day
        self.part = part

    def run(self) -> None:
        """Run the solution on each sample input and compare with the expected answers."""
        part_text = f", part {self.part}" if self.part else ""
        print(f"AoC-{self.year}, day {self.day}{part_text}: testing sample inputs")
        solution_dir_path = self.get_solution_dir_path(self.day)
        sample_input_answer_dict = self._get_sample_input_answer_dict()
        test_data = TestData(
            sample_input_answer_dict=sample_input_answer_dict,
            solution_dir_path=solution_dir_path,
        )

        failure_count = 0
        check_count = 0
        for input_file_name, all_expected_answers in test_data.entries.items():
            label = input_file_name.name.ljust(test_data.max_file_name_length)
            expected_answers = {
                part: expected
                for part, expected in all_expected_answers.items()
                if self.part is None or part == self.part
            }
            if not expected_answers:
                continue

            check_count += 1
            solution_instance = self.get_solution_instance(day=self.day, input_file_name=input_file_name.name)
            for part, expected in expected_answers.items():
                test_part_text = "" if self.part else f"part {part}"
                if expected is None:
                    print(f"{label}  {test_part_text} [yellow]- skipped, no expected answer[/yellow]")
                    continue
                answer = solution_instance.solve(part)
                if answer == expected:
                    print(f"{label}  {test_part_text} [green]✓ {answer}[/green]")
                else:
                    print(f"{label}  {test_part_text} [red]✗ got {answer}, expected {expected}[/red]")
                    failure_count += 1

        if check_count == 0:
            raise ValueError(f"no samples defined for part {self.part}")
        if failure_count > 0:
            raise ValueError(f"{failure_count} sample check(s) failed")
        print("[green]all sample checks passed[/green]")

    def _get_sample_input_answer_dict(self) -> SampleInputAnswerDict:
        """Return the `samples` declared on the day's Solution class."""
        solution_class = self.get_solution_class(self.day)
        return getattr(solution_class, "sample_input_answer_dict", {})
