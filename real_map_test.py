import math
import random

import osmnx as ox

from astar import astar
from dijkstra import dijkstra

graph_nx = ox.load_graphml("data/constanta_drive.graphml")

# Convertim in formatul algoritmilor tai: {nod: {vecin: cost_in_metri}}
graph = {n: {} for n in graph_nx.nodes}
for u, v, data in graph_nx.edges(data=True):
    length = float(data["length"])
    if v not in graph[u] or length < graph[u][v]:
        graph[u][v] = length          # pastram strada cea mai scurta

# Coordonate in metri aproximativi (scala fixa pentru toata zona)
lat0 = sum(float(d["y"]) for _, d in graph_nx.nodes(data=True)) / len(graph_nx)
m_per_deg_lat = 111_320
m_per_deg_lon = 111_320 * math.cos(math.radians(lat0))
coords = {
    n: (float(d["x"]) * m_per_deg_lon, float(d["y"]) * m_per_deg_lat)
    for n, d in graph_nx.nodes(data=True)
}

rng = random.Random(0)
nodes = list(graph)
tested = 0
identical = 0
max_rel_gap = 0.0
explored_d = []
explored_a = []

for _ in range(30):
    start, goal = rng.sample(nodes, 2)
    _, cost_d, e_d = dijkstra(graph, start, goal)
    _, cost_a, e_a = astar(graph, coords, start, goal, "euclid")
    if cost_d == float("inf"):
        continue                      # fara drum intre cele doua puncte
    tested += 1
    gap = abs(cost_a - cost_d) / cost_d
    max_rel_gap = max(max_rel_gap, gap)
    if gap < 1e-9:
        identical += 1
    explored_d.append(e_d)
    explored_a.append(e_a)

print(f"Perechi testate (cu drum): {tested}")
print(f"Costuri identice:          {identical} din {tested}")
print(f"Diferenta relativa maxima: {max_rel_gap:.6%}")
if tested:
    print(f"Mediana explorate - fara indiciu: {sorted(explored_d)[len(explored_d) // 2]}")
    print(f"Mediana explorate - cu indiciu:   {sorted(explored_a)[len(explored_a) // 2]}")