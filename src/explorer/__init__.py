import heapq
from math import inf


def main() -> None:
    print("Hello from explorer!")

    g = {
		"A": {"B": 4, "C": 4},
		"B": {"A": 4, "C": 2},
		"C": {"A": 4, "B": 2, "D": 3, "E": 1, "F": 6},
		"D": {"C": 3, "E": 3, "F": 2},
		"E": {"C": 1, "D": 3, "F": 3},
		"F": {"C": 6, "D": 2, "E": 3},
    }

    start = "A"
    end = "F"

    distances, parents = dijkstra(g, start)

    paths: list[str] = []
    parent = parents[end]
    while parent:
        paths.append(parent)
        parent = parents.get(parent)
    paths.reverse()

    print(f'distances: {distances}')
    print(f'most optimal path: {paths}')


def dijkstra(graph: dict[str, dict[str, int]], start: str):
    distances = { key: inf for key in graph }
    distances[start] = 0
    q = [(0, start)]

    parents: dict[str, str] = {}

    while q:
        current_distance, current_vertex = heapq.heappop(q)

        if current_distance > distances[current_vertex]:
            continue

        for v, e in graph[current_vertex].items():
            distance = current_distance + e
            if distance < distances[v]:
                distances[v] = distance
                heapq.heappush(q, (distance, v))
                parents[v] = current_vertex

    print(f'parents: {parents}')
    return distances, parents
