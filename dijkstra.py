import heapq


def dijkstra(graph, start, goal):
    """Cel mai ieftin drum de la start la goal.

    graph: dictionar {nod: {vecin: cost}}
    Returneaza (drum, cost_total, noduri_explorate).
    """
    dist = {start: 0}      # cel mai mic cost gasit pana acum pentru fiecare nod
    prev = {}              # de unde am venit in fiecare nod (ca sa refacem drumul)
    heap = [(0, start)]    # coada de prioritati: mereu iese cel mai ieftin nod
    visited = set()

    while heap:
        d, node = heapq.heappop(heap)
        if node in visited:
            continue       # intrare veche, am gasit deja ceva mai bun
        visited.add(node)
        if node == goal:
            break
        for neighbor, weight in graph[node].items():
            new_dist = d + weight
            if new_dist < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_dist
                prev[neighbor] = node
                heapq.heappush(heap, (new_dist, neighbor))

    if goal not in dist:
        return None, float("inf"), len(visited)   # nu exista drum

    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()
    return path, dist[goal], len(visited)


if __name__ == "__main__":
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"A": 4, "C": 1, "D": 5},
        "C": {"A": 2, "B": 1, "D": 8},
        "D": {"B": 5, "C": 8},
    }
    path, cost, explored = dijkstra(graph, "A", "D")
    print("Drum:", " -> ".join(path))
    print("Cost:", cost)
    print("Noduri explorate:", explored)