from astar import astar
from dijkstra import dijkstra
from grid_graph import make_grid

n = 60
graph, coords = make_grid(n, seed=0)

pairs = [
    ("colt la colt", (0, 0), (n - 1, n - 1)),
    ("aproape (5 pasi)", (30, 30), (33, 32)),
    ("mediu (20 pasi)", (20, 20), (30, 30)),
]

for label, start, goal in pairs:
    _, c_d, e_d = dijkstra(graph, start, goal)
    _, c_e, e_e = astar(graph, coords, start, goal, "euclid")
    _, c_m, e_m = astar(graph, coords, start, goal, "manhattan")
    print(f"\n{label}: {start} -> {goal}")
    print(f"  Fără indiciu (Dijkstra)      cost={c_d:.4f}  explorate={e_d}")
    print(f"  Cu indiciu 'linie dreaptă'   cost={c_e:.4f}  explorate={e_e}")
    print(f"  Cu indiciu 'ca taxiul'       cost={c_m:.4f}  explorate={e_m}")
