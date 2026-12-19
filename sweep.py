from dijkstra import dijkstra
from street_cost import edge_cost

# Aceleasi valori INVENTATE ca in demo_routes.py (copiate aici ca sa nu
# rulam demo-ul la import; le vom muta intr-un loc comun mai tarziu).
STREETS = {
    ("A", "B"): (100, 0.9, 0),
    ("B", "D"): (100, 0.9, 0),
    ("A", "C"): (150, 0.1, 0),
    ("C", "D"): (150, 0.1, 0),
}


def best_route(w_heat):
    graph = {"A": {}, "B": {}, "C": {}, "D": {}}
    for (u, v), (t, h, hz) in STREETS.items():
        cost = edge_cost(t, h, hz, 1, w_heat, 0)
        graph[u][v] = cost
        graph[v][u] = cost
    path, cost, _ = dijkstra(graph, "A", "D")
    return path, cost


previous = None
for i in range(0, 21):          # w = 0.0, 0.1, ... 2.0
    w = i / 10
    path, cost = best_route(w)
    if path != previous:
        print(f"w={w:.1f}  drum={' -> '.join(path)}  cost={cost:.1f}")
        previous = path