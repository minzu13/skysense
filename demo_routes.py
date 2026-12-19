from dijkstra import dijkstra
from street_cost import edge_cost

# (timp in secunde, intensitate caldura 0..1, pericol)
# VALORI INVENTATE, doar pentru a intelege mecanismul.
STREETS = {
    ("A", "B"): (100, 0.9, 0),
    ("B", "D"): (100, 0.9, 0),
    ("A", "C"): (150, 0.1, 0),
    ("C", "D"): (150, 0.1, 0),
}


def build_graph(w_time, w_heat, w_hazard):
    graph = {"A": {}, "B": {}, "C": {}, "D": {}}
    for (u, v), (t, h, hz) in STREETS.items():
        cost = edge_cost(t, h, hz, w_time, w_heat, w_hazard)
        graph[u][v] = cost
        graph[v][u] = cost
    return graph


for label, weights in [
    ("Cel mai rapid", (1, 0, 0)),
    ("Cel mai racoros", (1, 5, 0)),
]:
    graph = build_graph(*weights)
    path, cost, _ = dijkstra(graph, "A", "D")
    print(f"{label:<16} greutati={weights}  drum={' -> '.join(path)}  cost={cost:.1f}")