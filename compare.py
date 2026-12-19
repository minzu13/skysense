from astar import astar
from dijkstra import dijkstra
from grid_graph import make_grid

n = 60
graph, coords = make_grid(n, seed=0)
start, goal = (0, 0), (n - 1, n - 1)

_, cost_d, explored_d = dijkstra(graph, start, goal)
_, cost_a, explored_a = astar(graph, coords, start, goal)

print(f"Grila {n}x{n} = {n * n} noduri")
print(f"Dijkstra: cost={cost_d:.4f}  noduri explorate={explored_d}")
print(f"A*:       cost={cost_a:.4f}  noduri explorate={explored_a}")