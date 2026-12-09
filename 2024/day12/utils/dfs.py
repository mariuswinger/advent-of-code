from utilities.types import IndexInt2D


def run_dfs(start: IndexInt2D, plant_graph: dict[IndexInt2D, set[IndexInt2D]]) -> set[IndexInt2D]:
    region = set()
    _dfs_main_loop(current_node=start, region=region, graph=plant_graph)
    return region


def _dfs_main_loop(
    current_node: IndexInt2D,
    region: set[IndexInt2D],
    graph: dict[IndexInt2D, set[IndexInt2D]],
):
    if current_node in region:
        return
    region.add(current_node)

    for neighbour in graph[current_node]:
        _dfs_main_loop(
            current_node=neighbour,
            region=region,
            graph=graph,
        )
