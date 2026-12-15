from __future__ import annotations

from enum import StrEnum


class Traces(StrEnum):
    VERTICAL = "|"
    HORIZONTAL = "-"
    CORNER_F = "F"
    CORNER_7 = "7"
    CORNER_L = "L"
    CORNER_J = "J"

    @classmethod
    def values(cls) -> set[str]:
        return set({s.value for s in Traces})

    def get_print_time(self) -> int:
        """Return time it takes to print trace in ms."""
        match self:
            case Traces.VERTICAL:
                return 2
            case Traces.HORIZONTAL:
                return 3
            case Traces.CORNER_F:
                return 5
            case Traces.CORNER_7:
                return 7
            case Traces.CORNER_L:
                return 11
            case Traces.CORNER_J:
                return 13
