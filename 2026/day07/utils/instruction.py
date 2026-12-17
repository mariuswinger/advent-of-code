from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Protocol

from day07.utils.locations import LocationIndices


@dataclass
class Instruction(Protocol):
    def list_children(self) -> list[str]: ...


@dataclass
class CoordinateInstruction(Instruction):
    coordinates: tuple[int, int]

    def list_children(self) -> list[str]:
        return []


@dataclass
class RelativeCoordinateInstruction(Instruction):
    location: str
    offset: tuple[int, int]

    def list_children(self) -> list[str]:
        return [self.location]

    def get_coordinates(self, location_coordinates: tuple[int, int]) -> tuple[int, int]:
        return location_coordinates[0] + self.offset[0], location_coordinates[1] + self.offset[1]


@dataclass
class BetweenCoordinateInstruction(Instruction):
    location_1: str
    location_2: str

    def list_children(self) -> list[str]:
        return [self.location_1, self.location_2]

    def get_coordinates(
        self,
        location_1_coordinates: tuple[int, int],
        location_2_coordinates: tuple[int, int],
    ) -> tuple[int, int]:
        x = (location_1_coordinates[0] + location_2_coordinates[0]) // 2
        y = (location_1_coordinates[1] + location_2_coordinates[1]) // 2
        return x, y


@dataclass
class Instructions:
    instructions: list[tuple[str, Instruction]] = field(default_factory=list)
    location_indices: LocationIndices = field(default_factory=LocationIndices)

    def __iter__(self) -> Iterator[tuple[str, Instruction]]:
        return iter(self.instructions)

    def add(self, location: str, instruction: Instruction) -> None:
        self.instructions.append((location, instruction))
        match instruction:
            case CoordinateInstruction():
                pass
            case RelativeCoordinateInstruction():
                self.location_indices.add(location=instruction.location)
            case BetweenCoordinateInstruction():
                self.location_indices.add(location=instruction.location_1)
                self.location_indices.add(location=instruction.location_2)

    def get_index(self, location: str) -> int:
        """Return index of given location."""
        return self.location_indices[location]

    @property
    def location_count(self) -> int:
        """Return number of unique locations."""
        return len(self.location_indices)

    def to_dict(self) -> dict[str, list[Instruction]]:
        """Convert instruction tuple to dictionary."""
        out = {}
        for location, instruction in self:
            if location not in out:
                out[location] = [instruction]
            else:
                out[location].append(instruction)
        return out
