from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from itertools import product

import numpy as np
from day09.utils.traces import Traces

from common.map_base import Map2DBase
from common.types import IndexInt2D


@dataclass
class Neighbours:
    below: IndexInt2D
    above: IndexInt2D
    left: IndexInt2D
    right: IndexInt2D


@dataclass
class Mainboard(Map2DBase):
    _is_damaged: np.ndarray
    _is_obstructed: np.ndarray
    _is_trace: dict[Traces, np.ndarray]

    @classmethod
    def create(cls, map_list: list[list[str]]):
        """Create a Map instance from a list of lists."""
        original_map_base = Map2DBase.from_list(map_list)
        padded_map = np.pad(original_map_base.values, pad_width=(1,), constant_values=("#",))
        map_base = Map2DBase(values=padded_map)

        return cls(
            values=map_base.values,
            _is_damaged=np.isin(map_base.values, "."),
            _is_obstructed=np.isin(map_base.values, "#"),
            _is_trace={
                Traces.VERTICAL: np.isin(map_base.values, Traces.VERTICAL),
                Traces.HORIZONTAL: np.isin(map_base.values, Traces.HORIZONTAL),
                Traces.CORNER_F: np.isin(map_base.values, Traces.CORNER_F),
                Traces.CORNER_7: np.isin(map_base.values, Traces.CORNER_7),
                Traces.CORNER_L: np.isin(map_base.values, Traces.CORNER_L),
                Traces.CORNER_J: np.isin(map_base.values, Traces.CORNER_J),
            },
        )

    def is_trace(self, index: IndexInt2D, trace: Traces | None = None) -> bool:
        """Return True if index is of given trace, or any trace if None."""
        if trace is not None:
            return self._is_trace[trace][index]
        for trace_mask in self._is_trace.values():
            if trace_mask[index]:
                return True
        return False

    def is_obstructed(self, *index: IndexInt2D) -> bool:
        """Return True if any of the indices is obstructed."""
        for ind in index:
            if self._is_obstructed[ind]:
                return True
        return False

    def update_trace(self, row: int, col: int, trace: Traces) -> None:
        """Update (row, col) to have given trace."""
        self.values[row, col] = trace.value
        self._is_trace[trace][row, col] = True
        self._is_damaged[row, col] = False

    def get_neighbours(self, row: int, col: int) -> Neighbours:
        """Return neighbours of given (row, col)."""
        return Neighbours(
            below=(row + 1, col),
            above=(row - 1, col),
            left=(row, col - 1),
            right=(row, col + 1),
        )

    def fill_in_traces(self) -> Mainboard:
        updated_mainboard = deepcopy(self)
        for row, col in product(range(self.shape[0]), range(self.shape[1])):
            if not self._is_damaged[row, col]:
                continue
            candidate_traces = updated_mainboard.get_candidate_traces(row=row, col=col)
            if len(candidate_traces) == 1:
                updated_mainboard.update_trace(row=row, col=col, trace=candidate_traces[0])
        return updated_mainboard

    def get_candidate_traces(self, row: int, col: int) -> list[Traces]:
        """Get all traces fitting at given index.

        Assumes (row, col) is damaged trace.
        """
        neighbours = self.get_neighbours(row=row, col=col)
        is_candidate = {trace: self._can_trace_fit(neighbours=neighbours, trace=trace) for trace in Traces}
        return [key for key, value in is_candidate.items() if value]

    def get_total_print_time(self, row_multiplier: int, column_multiplier: int) -> int:
        total_printing_time = 0
        for row, col in product(range(self.shape[0]), range(self.shape[1])):
            if not self.is_trace((row, col)):
                continue
            position_factor = 1 + (row - 1) * row_multiplier + (col - 1) * column_multiplier
            trace = Traces(self.values[row, col])
            total_printing_time += position_factor * trace.get_print_time()

        return total_printing_time

    def _can_trace_fit(self, neighbours: Neighbours, trace: Traces) -> bool:
        """Return True if given trace fits besides the neighbours."""
        match trace:
            case Traces.VERTICAL:
                return self._vertical_trace_fits(neighbours)
            case Traces.HORIZONTAL:
                return self._horizontal_trace_fits(neighbours)
            case Traces.CORNER_F:
                return self._corner_f_trace_fits(neighbours)
            case Traces.CORNER_7:
                return self._corner_7_trace_fits(neighbours)
            case Traces.CORNER_L:
                return self._corner_l_trace_fits(neighbours)
            case Traces.CORNER_J:
                return self._corner_j_trace_fits(neighbours)

    def _has_connection_below(self, below: IndexInt2D) -> bool:
        """Return True if there is a connection below."""
        return (
            self.is_trace(below, Traces.VERTICAL)
            or self.is_trace(below, Traces.CORNER_L)
            or self.is_trace(below, Traces.CORNER_J)
        )

    def _has_connection_above(self, above: IndexInt2D) -> bool:
        """Return True if there is a connection above."""
        return (
            self.is_trace(above, Traces.VERTICAL)
            or self.is_trace(above, Traces.CORNER_F)
            or self.is_trace(above, Traces.CORNER_7)
        )

    def _has_connection_left(self, left: IndexInt2D) -> bool:
        """Return True if there is a connection to the left."""
        return (
            self.is_trace(left, Traces.HORIZONTAL)
            or self.is_trace(left, Traces.CORNER_F)
            or self.is_trace(left, Traces.CORNER_L)
        )

    def _has_connection_right(self, right: IndexInt2D) -> bool:
        """Return True if there is a connection to the right."""
        return (
            self.is_trace(right, Traces.HORIZONTAL)
            or self.is_trace(right, Traces.CORNER_7)
            or self.is_trace(right, Traces.CORNER_J)
        )

    def _can_connect_below(self, below: IndexInt2D) -> bool:
        return self._is_damaged[below] or self._has_connection_below(below)

    def _can_connect_above(self, above: IndexInt2D) -> bool:
        return self._is_damaged[above] or self._has_connection_above(above)

    def _can_connect_left(self, left: IndexInt2D) -> bool:
        return self._is_damaged[left] or self._has_connection_left(left)

    def _can_connect_right(self, right: IndexInt2D) -> bool:
        return self._is_damaged[right] or self._has_connection_right(right)

    def _vertical_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[above] or self._is_obstructed[below]:
            return False
        if self._has_connection_left(left) or self._has_connection_right(right):
            return False
        return self._can_connect_below(below) and self._can_connect_above(above)

    def _horizontal_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[left] or self._is_obstructed[right]:
            return False
        if self._has_connection_above(above) or self._has_connection_below(below):
            return False
        return self._can_connect_left(left) and self._can_connect_right(right)

    def _corner_f_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[below] or self._is_obstructed[right]:
            return False
        if self._has_connection_above(above) or self._has_connection_left(left):
            return False
        return self._can_connect_below(below) and self._can_connect_right(right)

    def _corner_7_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[below] or self._is_obstructed[left]:
            return False
        if self._has_connection_above(above) or self._has_connection_right(right):
            return False
        return self._can_connect_below(below) and self._can_connect_left(left)

    def _corner_l_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[above] or self._is_obstructed[right]:
            return False
        if self._has_connection_below(below) or self._has_connection_left(left):
            return False
        return self._can_connect_above(above) and self._can_connect_right(right)

    def _corner_j_trace_fits(self, neighbours: Neighbours) -> bool:
        below, above, left, right = neighbours.below, neighbours.above, neighbours.left, neighbours.right
        if self._is_obstructed[above] or self._is_obstructed[left]:
            return False
        if self._has_connection_below(below) or self._has_connection_right(right):
            return False
        return self._can_connect_above(above) and self._can_connect_left(left)
