import pytest

from astar import astar
from dijkstra import dijkstra
from grid_graph import make_grid


def test_astar_matches_dijkstra_cost():
    graph, coords = make_grid(15, seed=1)
    pairs = [
        ((0, 0), (14, 14)),
        ((3, 7), (12, 2)),
        ((0, 14), (14, 0)),
        ((5, 5), (6, 5)),
    ]
    for start, goal in pairs:
        _, cost_d, _ = dijkstra(graph, start, goal)
        _, cost_a, _ = astar(graph, coords, start, goal)
        assert cost_a == pytest.approx(cost_d)


def test_astar_no_path():
    graph = {"A": {}, "B": {}}
    coords = {"A": (0, 0), "B": (1, 1)}
    path, cost, _ = astar(graph, coords, "A", "B")
    assert path is None
    assert cost == float("inf")