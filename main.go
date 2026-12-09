package main

import (
	"log/slog"
	"os"
	"slices"

	"github.com/bingbeann/explorer/finder"
)

func main() {
	logger := slog.New(slog.NewTextHandler(os.Stdout, &slog.HandlerOptions{
		Level: slog.LevelDebug,
	}))

	finderService := &finder.Service{
		Logger: logger,
	}

	graph := finder.Graph{
		"A": {"B": 4, "C": 4},
		"B": {"A": 4, "C": 2},
		"C": {"A": 4, "B": 2, "D": 3, "E": 1, "F": 6},
		"D": {"C": 3, "E": 3, "F": 2},
		"E": {"C": 1, "D": 3, "F": 3},
		"F": {"C": 6, "D": 2, "E": 3},
	}

	start := "A"
	end := "F"
	vertexDistances, parents := finderService.Dijkstra(graph, start)

	paths := make([]string, 0)
	parent := parents[end]
	for parent != "" {
		paths = append(paths, parent)
		parent = parents[parent]
	}
	slices.Reverse(paths)

	logger.Info(
		"result",
		slog.Any("vertex_distances", vertexDistances),
		slog.Any("most_optimal_path", paths),
	)
}
