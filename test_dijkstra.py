from dijkstra import dijkstra

GRAPH = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8},
    "D": {"B": 5, "C": 8},
}


def test_finds_cheapest_path():
    path, cost, _ = dijkstra(GRAPH, "A", "D")
    assert path == ["A", "C", "B", "D"]
    assert cost == 8


def test_start_equals_goal():
    path, cost, _ = dijkstra(GRAPH, "A", "A")
    assert path == ["A"]
    assert cost == 0


def test_no_path_returns_none():
    disconnected = {"A": {"B": 1}, "B": {"A": 1}, "C": {}}
    path, cost, _ = dijkstra(disconnected, "A", "C")
    assert path is None
    assert cost == float("inf")
