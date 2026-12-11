import heapq
from math import inf


def main() -> None:
    print("Hello from explorer!")

    graph = {
		"A": {"B": 4, "C": 4},
		"B": {"A": 4, "C": 2},
		"C": {"A": 4, "B": 2, "D": 3, "E": 1, "F": 6},
		"D": {"C": 3, "E": 3, "F": 2},
		"E": {"C": 1, "D": 3, "F": 3},
		"F": {"C": 6, "D": 2, "E": 3},
    }

    start = "A"
    end = "F"

    distances, parents = dijkstra(graph, start, end)

    paths: list[str] = []
    v = end
    while v:
        paths.append(v)
        v = parents.get(v)
    paths.reverse()

    print(f'distances: {distances}')
    print(f'most optimal path: {paths}')


def dijkstra(graph: dict[str, dict[str, int]], start: str, end: str):
    distances = { key: inf for key in graph }
    distances[start] = 0
    q = [(0, start)]

    parents: dict[str, str] = {}

    while q:
        current_distance, current_vertex = heapq.heappop(q)

        # At this point `current_vertex` already visited by all neighbouring
        # vertexes and is in optimal condition, no need to revisit the edges
        # back to them.
        if current_vertex == end:
            break

        if current_distance > distances[current_vertex]:
            continue

        for vertex, edge in graph[current_vertex].items():
            distance = current_distance + edge
            if distance < distances[vertex]:
                distances[vertex] = distance
                heapq.heappush(q, (distance, vertex))
                parents[vertex] = current_vertex

    return distances, parents
