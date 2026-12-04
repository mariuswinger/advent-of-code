from dataclasses import dataclass

import numpy as np
from day03.utils.tree_index import TreeIndex

from utilities.map_base import Map2DBase


@dataclass
class TreeMap(Map2DBase):
    is_tree: np.ndarray

    @classmethod
    def create(cls, map_list: list[list[str]]):
        """Create a Map instance from a list of lists."""
        map_base = Map2DBase.from_list(map_list)
        is_tree = np.zeros(map_base.shape, dtype=bool)
        is_tree[map_base.values == "#"] = True
        return cls(values=map_base.values, is_tree=is_tree)

    def is_tree_in_map(self, index: TreeIndex) -> bool:
        """Return True if index is in map and is a tree."""
        if not self.is_position_inside_map(row=index.x, col=index.y):
            return False
        return self.is_tree[index.x, index.y]

    def is_square_inside_map(self, corner_1: TreeIndex, square_size: int) -> bool:
        """Return True if square of given size starting at corner 1 is in map."""
        if not self.is_position_inside_map(row=corner_1.x, col=corner_1.y + square_size - 1):
            return False
        if not self.is_position_inside_map(row=corner_1.x + square_size - 1, col=corner_1.y):
            return False
        return True

    def display(self) -> None:
        if max(self.shape) > 10:
            print(f"\n{self.values}")
        for row in self.values:
            print(" ".join(row))

    def display_index(self, index: TreeIndex) -> None:
        if max(self.shape) > 10:
            print("values too large to display")
        for row_count, row in enumerate(self.values):
            if row_count == index.x:
                out_row = row.copy()
                out_row[index.y] = "O"
                print(" ".join(out_row))
            else:
                print(" ".join(row))
