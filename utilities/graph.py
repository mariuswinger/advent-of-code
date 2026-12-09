from __future__ import annotations

from dataclasses import dataclass, field
from typing import Self

from utilities.types import Index2D


@dataclass
class Graph[T]:
    """Class representing an undirected graph."""

    vertices: set[T] = field(default_factory=set)
    edges: set[Index2D[T]] = field(default_factory=set)

    def __contains__(self, vertex: T) -> bool:
        """Return True if vertex is in graph."""
        return vertex in self.vertices

    def __len__(self) -> int:
        """Return number of vertices."""
        return len(self.vertices)

    def add_vertex(self, vertex: T) -> Self:
        """Add vertex to graph."""
        if vertex in self:
            return self
        self.vertices.add(vertex)
        return self

    def add_vertices(self, *vertices: T) -> Self:
        """Add vertices to graph."""
        for vertex in vertices:
            self.add_vertex(vertex)
        return self

    def has_edge(self, edge: Index2D[T]) -> bool:
        """Return True if edge is in graph."""
        return edge in self.edges

    def add_edge(self, edge: Index2D[T]) -> Self:
        """Add edge to graph."""
        if self.has_edge(edge):
            return self
        self.add_vertices(*edge)
        self.edges.add(edge)
        return self

    def merge(self, graph: Graph[T]) -> Self:
        """Merge two graph objects."""
        self.vertices = {*self.vertices, *graph.vertices}
        self.edges = {*self.edges, *graph.edges}
        return self
