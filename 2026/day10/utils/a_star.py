import heapq as hq
from collections import defaultdict
from dataclasses import dataclass

import numpy as np
from day10.utils.graph import Direction, PathConnectedGraph
from day10.utils.heuristic_function import HeuristicFunction

from common.types import IndexInt2D

IndexInt2DTuple = tuple[IndexInt2D, ...]


@dataclass
class AStar:
    graph: PathConnectedGraph
    start_index: IndexInt2D
    stop_index: IndexInt2D

    def run(self, heuristic: HeuristicFunction[IndexInt2D]) -> int:
        """Run A-Star search for shortest path between start and stop."""
        g_scores: defaultdict[IndexInt2D, float] = defaultdict(lambda: np.inf)
        f_scores: defaultdict[IndexInt2D, float] = defaultdict(lambda: np.inf)

        # g_scores has current shortest path from start to node
        g_scores[self.start_index] = 0

        # f_scores[node] := g_scores[node] + heuristic(node), best guess for how cheap a path going through node is
        f_scores[self.start_index] = heuristic(node=self.start_index)

        open: list[tuple[float, IndexInt2D]] = [(f_scores[self.start_index], self.start_index)]

        while open:
            f_score, current = hq.heappop(open)
            if current == self.stop_index:
                return int(g_scores[current])

            if f_score > f_scores[current]:
                # stale entry in queue, have already found a better path
                continue

            for _, neighbour in self.graph[current]:
                neighbour_g_score = g_scores[current] + 1
                if neighbour_g_score < g_scores[neighbour]:
                    # new path is better:
                    g_scores[neighbour] = neighbour_g_score
                    f_scores[neighbour] = neighbour_g_score + heuristic(node=neighbour)
                    hq.heappush(open, (f_scores[neighbour], neighbour))

        raise ValueError("not able to find a shortest path")


@dataclass
class AStarNDim:
    graphs: tuple[PathConnectedGraph, ...]
    start_index: IndexInt2DTuple
    stop_index: IndexInt2DTuple

    def __post_init__(self) -> None:
        graph_count = len(self.graphs)
        if len(self.start_index) != graph_count:
            raise ValueError("number of start indices 2D tuples must equal number of graphs")
        if len(self.stop_index) != graph_count:
            raise ValueError("number of stop indices 2D tuples must equal number of graphs")

    def run(self, heuristic: HeuristicFunction[IndexInt2DTuple]) -> int:
        """Run A-Star search for shortest path between start and stop."""
        g_scores: defaultdict[IndexInt2DTuple, float] = defaultdict(lambda: np.inf)
        f_scores: defaultdict[IndexInt2DTuple, float] = defaultdict(lambda: np.inf)

        # g_scores has current shortest path from start to node
        g_scores[self.start_index] = 0

        # f_scores[node] := g_scores[node] + heuristic(node), best guess for how cheap a path going through node is
        f_scores[self.start_index] = heuristic(node=self.start_index)

        open: list[tuple[float, IndexInt2DTuple]] = [(f_scores[self.start_index], self.start_index)]

        while open:
            f_score, current = hq.heappop(open)
            if current == self.stop_index:
                return int(g_scores[current])

            if f_score > f_scores[current]:
                # stale entry in queue, have already found a better path
                continue

            for neighbour in self._get_neighbours(current):
                neighbour_g_score = g_scores[current] + 1
                if neighbour_g_score < g_scores[neighbour]:
                    # new path is better:
                    g_scores[neighbour] = neighbour_g_score
                    f_scores[neighbour] = neighbour_g_score + heuristic(node=neighbour)
                    hq.heappush(open, (f_scores[neighbour], neighbour))

        raise ValueError("not able to find a shortest path")

    def _get_neighbours(self, index: IndexInt2DTuple) -> set[IndexInt2DTuple]:
        neighbours = set({})
        for direction in Direction:
            # can only go either UP, RIGHT, DOWN or LEFT
            indices = tuple([graph[index[i]][direction] or index[i] for i, graph in enumerate(self.graphs)])
            neighbours.add(indices)
        return neighbours
