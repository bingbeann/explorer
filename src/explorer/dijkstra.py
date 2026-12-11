import heapq
import math

def dijkstra(graph: dict[str, dict[str, int]], start: str, end: str):
    distances = { key: math.inf for key in graph }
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
