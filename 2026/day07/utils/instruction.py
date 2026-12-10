from dataclasses import dataclass
from typing import Protocol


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
