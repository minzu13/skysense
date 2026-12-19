import random
import statistics
import time

from astar import astar
from dijkstra import dijkstra
from grid_graph import make_grid

LABELS = {
    "dijkstra": "Fara indiciu (Dijkstra)",
    "euclid": "Indiciu 'linie dreapta'",
    "manhattan": "Indiciu 'ca taxiul'",
}


def benchmark(n, num_pairs=50, seed=0):
    graph, coords = make_grid(n, seed=seed)
    rng = random.Random(seed + 1)
    nodes = list(graph)

    explored = {"dijkstra": [], "euclid": [], "manhattan": []}
    seconds = {"dijkstra": [], "euclid": [], "manhattan": []}

    for _ in range(num_pairs):
        start, goal = rng.sample(nodes, 2)
        costs = {}

        t0 = time.perf_counter()
        _, costs["dijkstra"], e = dijkstra(graph, start, goal)
        seconds["dijkstra"].append(time.perf_counter() - t0)
        explored["dijkstra"].append(e)

        for name in ("euclid", "manhattan"):
            t0 = time.perf_counter()
            _, costs[name], e = astar(graph, coords, start, goal, name)
            seconds[name].append(time.perf_counter() - t0)
            explored[name].append(e)

        # Verificare: toate metodele trebuie sa gaseasca acelasi cost
        for name in ("euclid", "manhattan"):
            assert abs(costs[name] - costs["dijkstra"]) < 1e-9, (
                f"Costuri diferite pentru {start}->{goal}: {costs}"
            )

    print(f"\nGrila {n}x{n} = {n * n} noduri, {num_pairs} perechi aleatoare")
    print(f"{'metoda':<27}{'mediana explorate':>20}{'mediana timp (ms)':>20}")
    for name in ("dijkstra", "euclid", "manhattan"):
        med_e = statistics.median(explored[name])
        med_t = statistics.median(seconds[name]) * 1000
        print(f"{LABELS[name]:<27}{med_e:>20.0f}{med_t:>20.2f}")


if __name__ == "__main__":
    for n in (20, 40, 80):
        benchmark(n)
    print("\nToate costurile au fost identice.")	