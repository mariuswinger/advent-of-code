from __future__ import annotations

from collections import deque
from dataclasses import dataclass

import numpy as np
from day10.utils.graph import PathConnectedGraph, PossibleMoves

from common.map_base import Map2DBase
from common.types import IndexInt2D


@dataclass
class RegionMap(Map2DBase):
    _is_crystal: np.ndarray
    _is_robot: np.ndarray
    _is_shelter: np.ndarray

    @property
    def shelter_indices(self) -> list[IndexInt2D]:
        """Return list of indices for shelters."""
        return [(int(index[0]), int(index[1])) for index in np.stack(np.where(self._is_shelter), axis=-1)]

    @property
    def robot_starting_indices(self) -> list[IndexInt2D]:
        """Return list of indices for robots starting."""
        return [(int(index[0]), int(index[1])) for index in np.stack(np.where(self._is_robot), axis=-1)]

    @classmethod
    def create(cls, map_list: list[list[str]]):
        """Create a Map instance from a list of lists."""
        map_base = Map2DBase.from_list(map_list)
        return cls(
            values=map_base.values,
            _is_robot=np.isin(map_base.values, "@"),
            _is_crystal=np.isin(map_base.values, "#"),
            _is_shelter=np.isin(map_base.values, "S"),
        )

    def get_possible_moves_at_index(self, index: IndexInt2D) -> PossibleMoves:
        """Return possible moves for a given index."""
        return PossibleMoves(
            up=(index[0] - 1, index[1]) if not self._is_crystal[index[0] - 1, index[1]] else None,
            right=(index[0], index[1] + 1) if not self._is_crystal[index[0], index[1] + 1] else None,
            down=(index[0] + 1, index[1]) if not self._is_crystal[index[0] + 1, index[1]] else None,
            left=(index[0], index[1] - 1) if not self._is_crystal[index[0], index[1] - 1] else None,
        )

    def get_path_connected_graph(self, start_index: IndexInt2D) -> tuple[PathConnectedGraph, IndexInt2D, IndexInt2D]:
        """Return graph of path connected component of region.

        Also return start and stop indices for the robot.
        """
        if self._is_crystal[start_index]:
            raise ValueError("cannot start at crystal node")

        graph = PathConnectedGraph(connections={})
        queue = deque([start_index])
        while queue:
            current = queue.popleft()
            graph[current] = self.get_possible_moves_at_index(index=current)
            for _, neighbouring_path in graph[current]:
                if neighbouring_path in graph:
                    continue
                queue.append(neighbouring_path)

        shelter_indices_in_graph = graph.vertices.intersection(self.shelter_indices)
        if len(shelter_indices_in_graph) != 1:
            raise ValueError("graph must have exactly one shelter")
        stop_index = shelter_indices_in_graph.pop()

        return (graph, start_index, stop_index)

    def get_path_connected_graphs(self) -> list[tuple[PathConnectedGraph, IndexInt2D, IndexInt2D]]:
        """Return graphs of path connected components of region along with start and stop index."""
        return [self.get_path_connected_graph(start_index) for start_index in self.robot_starting_indices]
