from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject
from utilities.solution.part import Part


class SolveCommand(CommandBase):
    day: Day
    part: Part

    def __init__(self, context: ContextObject, day: Day, part: Part):
        super().__init__(context=context)
        self.day = day
        self.part = part

    def run(self) -> None:
        """Return answer to the requested part with the given input choice."""
        print(f"AoC-{self.year}, day {self.day}, part {self.part}")
        print("computing solution with input from 'input.txt'...")
        solution_instance = self.get_solution_instance(day=self.day)
        solution = solution_instance.solve(self.part)
        print(f"solution: {solution}")
