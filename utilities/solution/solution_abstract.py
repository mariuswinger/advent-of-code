from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path
from typing import Any, ClassVar

from utilities.repository.client.file_client import FileClient
from utilities.repository.crypt_file_repository import get_crypt_file_repository
from utilities.solution.part import Part
from utilities.solution.test_sample import Sample


class SolutionAbstract(ABC):
    """Abstract base class for each day of AoC."""

    raw_data: list[str]
    samples: ClassVar[Sequence[Sample]] = ()

    def __init__(self, input_file_path: Path):
        crypt_file_repository = get_crypt_file_repository()
        if not input_file_path.exists():
            print("no input file found, trying to create from encrypted input file...")
            encrypted_input_file_path = input_file_path.with_name(f"{input_file_path.name}.ENCRYPTED")
            crypt_file_repository.decrypt_file(file_path=encrypted_input_file_path)
        self.raw_data = FileClient().read_lines(file_path=input_file_path)
        self._parse_input()

    @abstractmethod
    def _parse_input(self) -> Any:
        pass

    @abstractmethod
    def part_a(self) -> int | str:
        pass

    @abstractmethod
    def part_b(self) -> int | str:
        pass

    def solve(self, part: Part) -> int | str:
        """Return solution for the given part."""
        if part == Part.A:
            return self.part_a()
        else:
            return self.part_b()
