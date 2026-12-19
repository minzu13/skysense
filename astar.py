import heapq
import math


def astar(graph, coords, start, goal, heuristic="euclid"):
    """A* cu euristica aleasa: 'euclid' (linie dreapta) sau 'manhattan'.

    Corect doar daca euristica nu supraestimeaza niciodata costul real.
    Pe grila din grid_graph.py (pasi orizontali/verticali, cost >= 1)
    ambele variante respecta asta.
    Returneaza (drum, cost_total, noduri_explorate).
    """
    if heuristic not in ("euclid", "manhattan"):
        raise ValueError(f"euristica necunoscuta: {heuristic}")

    def h(node):
        (x1, y1), (x2, y2) = coords[node], coords[goal]
        if heuristic == "manhattan":
            return abs(x1 - x2) + abs(y1 - y2)
        return math.dist((x1, y1), (x2, y2))

    g = {start: 0}
    prev = {}
    heap = [(h(start), start)]
    visited = set()

    while heap:
        _, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            break
        for neighbor, weight in graph[node].items():
            new_g = g[node] + weight
            if new_g < g.get(neighbor, float("inf")):
                g[neighbor] = new_g
                prev[neighbor] = node
                heapq.heappush(heap, (new_g + h(neighbor), neighbor))

    if goal not in g:
        return None, float("inf"), len(visited)

    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()
    return path, g[goal], len(visited)