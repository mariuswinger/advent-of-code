from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from common.types import IndexInt2D


class Direction(StrEnum):
    UP = "U"
    RIGHT = "R"
    DOWN = "D"
    LEFT = "L"


@dataclass
class PossibleMoves:
    up: IndexInt2D | None = None
    right: IndexInt2D | None = None
    down: IndexInt2D | None = None
    left: IndexInt2D | None = None

    def __getitem__(self, key: Direction) -> IndexInt2D | None:
        match key:
            case Direction.UP:
                return self.up
            case Direction.RIGHT:
                return self.right
            case Direction.DOWN:
                return self.down
            case Direction.LEFT:
                return self.left

    def to_dict(self) -> dict[Direction, IndexInt2D]:
        """Convert PossibleMoves to dictionary."""
        out = {}
        if self.up:
            out[Direction.UP] = self.up
        if self.right:
            out[Direction.RIGHT] = self.right
        if self.down:
            out[Direction.DOWN] = self.down
        if self.left:
            out[Direction.LEFT] = self.left
        return out

    def __iter__(self):
        return iter(self.to_dict().items())


@dataclass
class PathConnectedGraph:
    connections: dict[IndexInt2D, PossibleMoves]

    @property
    def vertices(self) -> set[IndexInt2D]:
        """Return vertices of graph."""
        return set(self.connections)

    def __getitem__(self, key: IndexInt2D) -> PossibleMoves:
        return self.connections[key]

    def __setitem__(self, key: IndexInt2D, value: PossibleMoves) -> None:
        self.connections[key] = value

    def __contains__(self, vertex: IndexInt2D) -> bool:
        """Return True if vertex is in graph."""
        return vertex in self.connections
