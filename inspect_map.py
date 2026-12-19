import osmnx as ox

graph = ox.load_graphml("data/constanta_drive.graphml")
nodes = ox.graph_to_gdfs(graph, edges=False)

west, south, east, north = nodes.total_bounds
print(f"Longitudine: {west:.4f} .. {east:.4f}")
print(f"Latitudine:  {south:.4f} .. {north:.4f}")

# Lungimea segmentelor, in km (atributul 'length' este in metri)
total_m = sum(d.get("length", 0) for _, _, d in graph.edges(data=True))
print(f"Lungime totala segmente: {total_m / 1000:.0f} km")