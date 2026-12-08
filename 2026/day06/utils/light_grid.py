from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt


@dataclass
class Edges:
    edges: set[int]

    @property
    def cardinality(self) -> int:
        """Return number of edges."""
        return len(self.edges)

    def add_edge(self, *light_id: int) -> None:
        """Add an edge to class."""
        self.edges.update(light_id)

    def as_list(self) -> list[int]:
        """Return edges as a list."""
        return list(self.edges)


class LightGrid:
    edge_map: dict[int, Edges]
    _side_length: int
    _id_count: int

    def __init__(self, edge_map: dict[int, Edges]) -> None:
        self.edge_map = edge_map
        light_ids = set(self.edge_map.keys())
        for light_edges in self.edge_map.values():
            light_ids.update(light_edges.edges)

        side_length_float = np.sqrt(len(light_ids))
        side_length = int(side_length_float)
        if int(side_length_float) != side_length_float:
            raise ValueError("invalid grid. Must be square")
        self._side_length = side_length

    @property
    def side_length(self) -> int:
        """Return the side length."""
        return self._side_length

    def get_corner_ids(self) -> set[int]:
        """Get ids of the corners of the grid."""
        corners = set({})
        for light_id, edges in self.edge_map.items():
            if edges.cardinality == 2:
                corners.add(light_id)
        return corners

    def to_numpy_array(self) -> npt.NDArray[np.int32]:
        """Return the grid as a numpy array."""
        side_length = self.side_length
        array = np.zeros(shape=(side_length, side_length)).astype(np.int32)

        current_light = self.get_corner_ids().pop()
        # best guess on orientation (might be mirrored, transposed, etc.):
        right_light, down_light = self.edge_map[current_light].as_list()
        diagonal_light = (
            self.edge_map[right_light]
            .edges.intersection(self.edge_map[down_light].edges)
            .difference((current_light,))
            .pop()
        )
        array[0, 0] = current_light
        array[0, 1] = right_light
        array[1, 0] = down_light
        visited = set({current_light, right_light, down_light})

        for column_index in range(1, side_length - 1):
            # shift lights
            left_light = current_light
            current_light = right_light
            down_light = diagonal_light
            right_light = self.edge_map[current_light].edges.difference({left_light, down_light}).pop()
            diagonal_light = (
                self.edge_map[right_light]
                .edges.intersection(self.edge_map[down_light].edges)
                .difference((current_light,))
                .pop()
            )
            array[0, column_index] = current_light
            array[0, column_index + 1] = right_light
            array[1, column_index] = down_light
            visited.update({current_light, right_light, down_light})

            if column_index == side_length - 2:
                array[1, column_index + 1] = diagonal_light
                visited.add(diagonal_light)

        for row_index in range(1, side_length - 1):
            for column_index, current_light in enumerate(array[row_index]):
                down_light = self.edge_map[int(current_light)].edges.difference(visited).pop()
                array[row_index + 1, column_index] = down_light
                visited.add(down_light)
        return array
