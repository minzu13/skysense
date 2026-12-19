import os

import osmnx as ox

PLACE = "Constanța, Romania"

graph = ox.graph_from_place(PLACE, network_type="drive")

print(f"Loc: {PLACE}")
print(f"Intersectii (noduri): {graph.number_of_nodes()}")
print(f"Segmente de strada (muchii): {graph.number_of_edges()}")

os.makedirs("data", exist_ok=True)
ox.save_graphml(graph, "data/constanta_drive.graphml")
print("Salvat in data/constanta_drive.graphml")