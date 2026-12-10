import numpy as np
from day05.utils.button import (
    AppendButton,
    BackspaceButton,
    Button,
    DivideButton,
    MultiplyButton,
    OctalButton,
    ReplaceButton,
)
from day05.utils.button_presses import ButtonPresses
from day05.utils.input_arguments import InputArgumentsA, InputArgumentsB

from cli.utils.part import Part
from cli.utils.testing import Sample
from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA(max_button_presses=3)
    input_arguments_b: InputArgumentsB = InputArgumentsB(max_button_presses=10**6, max_display_digits=4)

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", part=Part.A, expected_answer=4268),
        Sample(input_file_name="sample_input.txt", part=Part.B, expected_answer=35332647),
    ]

    buttons: list[Button]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        buttons = []
        for button in self.raw_data[0].split(" "):
            raw = button.strip("[").strip("]")
            match raw:
                case b if len(b) == 1:
                    buttons.append(AppendButton(raw_str=button, value=int(b[0])))
                case b if "*" in b:
                    buttons.append(MultiplyButton(raw_str=button, value=int(b[1])))
                case b if "/" in b:
                    buttons.append(DivideButton(raw_str=button, value=int(b[1])))
                case b if "->" in b:
                    buttons.append(ReplaceButton(raw_str=button, value_1=int(b[0]), value_2=int(b[-1])))
                case b if "oct" in b:
                    buttons.append(OctalButton(raw_str=button))
                case b if "bksp" in b:
                    buttons.append(BackspaceButton(raw_str=button))
        self.buttons = buttons

    def part_a(self) -> int:
        """Solve part a."""
        button_presses = [ButtonPresses.default()]
        for _ in range(self.input_arguments_a.max_button_presses):
            button_presses.append(button_presses[-1].add_button_press(*self.buttons))

        return int(np.sum(button_presses[-1].reachable_values))

    def part_b(self) -> int:
        """Solve part b."""
        button_presses = [ButtonPresses.default()]
        added_values = 1
        while added_values != 0:
            current = button_presses[-1]
            new = current.add_button_press(*self.buttons, max_display_length=self.input_arguments_b.max_display_digits)
            button_presses.append(new)
            added_values = len(new.reachable_values) - len(current.reachable_values)

        return int(np.sum(button_presses[-1].reachable_values))
