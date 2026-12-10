from day04.utils.barcode import Barcode
from day04.utils.input_arguments import InputArgumentsA, InputArgumentsB

from cli.utils.part import Part
from cli.utils.testing import Sample
from utilities.solution_abstract import SolutionAbstract


class Solution(SolutionAbstract):
    raw_data: list[str]

    # additional input arguments
    input_arguments_a: InputArgumentsA = InputArgumentsA()
    input_arguments_b: InputArgumentsB = InputArgumentsB()

    # expected answers from sample inputs
    samples = [
        Sample(input_file_name="sample_input.txt", part=Part.A, expected_answer=16),
        Sample(input_file_name="sample_input_2.txt", part=Part.B, expected_answer=16),
    ]

    barcodes: list[Barcode]

    def _parse_input(self):
        """Parse input from self.raw_data."""
        barcodes = []
        for barcode in self.raw_data:
            barcodes.append(Barcode(barcode))
        self.barcodes = barcodes

    def part_a(self) -> int:
        """Solve part a."""
        total_instruction_count = 0
        for barcode in self.barcodes:
            total_instruction_count += barcode.get_smallest_generator_length()

        return total_instruction_count

    def part_b(self) -> int:
        """Solve part b."""
        barcode_value = ""
        for barcode in self.barcodes:
            barcode_value += barcode.value
        barcode = Barcode(barcode_value)
        return barcode.get_smallest_generator_length()
