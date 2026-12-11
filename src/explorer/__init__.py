from explorer import dijkstra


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

    distances, parents = dijkstra.dijkstra(graph, start, end)

    paths: list[str] = []
    v = end
    while v:
        paths.append(v)
        v = parents.get(v)
    paths.reverse()

    print(f'distances: {distances}')
    print(f'most optimal path: {paths}')
