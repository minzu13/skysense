import random


def make_grid(n, seed=0):
    """Grila n x n. Fiecare nod are coordonate, iar fiecare strada
    costa intre 1.0 si 2.0 (mereu >= distanta in linie dreapta, adica 1)."""
    rng = random.Random(seed)
    graph = {(i, j): {} for i in range(n) for j in range(n)}
    coords = {(i, j): (i, j) for i in range(n) for j in range(n)}
    for i in range(n):
        for j in range(n):
            for di, dj in ((1, 0), (0, 1)):
                ni, nj = i + di, j + dj
                if ni < n and nj < n:
                    w = 1 + rng.random()
                    graph[(i, j)][(ni, nj)] = w
                    graph[(ni, nj)][(i, j)] = w
    return graph, coords