from typing import Protocol

import numpy as np

from common.types import IndexInt2D


class HeuristicFunction[T](Protocol):
    def __call__(self, node: T) -> float: ...


def manhattan_norm(node: IndexInt2D) -> float:
    return float(np.abs(node[0]) + np.abs(node[1]))


def manhattan_distance(goal: IndexInt2D) -> HeuristicFunction[IndexInt2D]:
    def manhattan_curry(node: IndexInt2D) -> float:
        return manhattan_norm(node=(node[0] - goal[0], node[1] - goal[1]))

    return manhattan_curry


def max_manhattan_distance(goal: tuple[IndexInt2D, ...]) -> HeuristicFunction[tuple[IndexInt2D, ...]]:
    def max_manhattan_curry(node: tuple[IndexInt2D, ...]) -> float:
        return float(np.max([manhattan_distance(goal=goal_i)(node[i]) for i, goal_i in enumerate(goal)]))

    return max_manhattan_curry


def max_distance_from_goal(
    distances_from_goal: tuple[dict[IndexInt2D, float], ...],
) -> HeuristicFunction[tuple[IndexInt2D, ...]]:
    def max_distance_from_goal_curry(node: tuple[IndexInt2D, ...]) -> float:
        return float(np.max([distances_from_goal[i][coord] for i, coord in enumerate(node)]))

    return max_distance_from_goal_curry
