import heapq as hq
from dataclasses import dataclass

import numpy as np
from day10.utils.graph import PathConnectedGraph

from common.types import IndexInt2D

Distances = dict[IndexInt2D, float]


@dataclass
class Dijkstra:
    graph: PathConnectedGraph
    start_index: IndexInt2D

    def run(self) -> Distances:
        """Run Dijkstras algorithm.

        Uses a binary priority queue.
        """
        distances: Distances = {self.start_index: 0}
        queue: list[tuple[float, IndexInt2D]] = [(0, self.start_index)]

        while queue:
            distance, node = hq.heappop(queue)

            if distance > distances[node]:
                # stale entry in queue, have already found a shorter path
                continue

            for _, neighbour in self.graph[node]:
                updated_distance = distance + 1
                if updated_distance < distances.get(neighbour, np.inf):
                    distances[neighbour] = updated_distance
                    hq.heappush(queue, (updated_distance, neighbour))

        return distances

    def get_shortest_distance_to_stop(self, stop_index: IndexInt2D) -> int:
        if stop_index not in self.graph:
            raise ValueError("stop index not in graph")
        distances = self.run()
        return int(distances[stop_index])
