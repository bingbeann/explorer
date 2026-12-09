package finder

import (
	"container/heap"
	"log/slog"
	"math"

	"github.com/bingbeann/explorer/queue"
)

type Graph map[string]map[string]float64

type Service struct {
	Logger *slog.Logger
}

func (s *Service) Dijkstra(g Graph, start string) (map[string]float64, map[string]string) {
	distances := make(map[string]float64, len(g))
	for v := range g {
		distances[v] = math.Inf(0)
	}
	distances[start] = 0

	parents := make(map[string]string, 0)

	pq := make(queue.PriorityQueue, 1)
	pq[0] = &queue.Item{
		Vertex:   start,
		Distance: 0,
		Index:    0,
	}

	for pq.Len() > 0 {
		s.Logger.Debug("current queue", slog.Int("count", len(pq)))
		item := pq.Pop().(*queue.Item)

		// Skip if already found shorter path
		if item.Distance > distances[item.Vertex] {
			continue
		}

		i := len(pq)
		for v, e := range g[item.Vertex] {
			d := item.Distance + e
			s.Logger.Debug("explore", slog.String("from", item.Vertex), slog.String("to", v), slog.Float64("distance", d))
			if d < distances[v] {
				s.Logger.Debug("found shorter path")
				distances[v] = d
				newItem := &queue.Item{
					Vertex:   v,
					Distance: d,
					Index:    i,
				}
				s.Logger.Debug("new item", slog.Any("item", newItem))
				heap.Push(&pq, newItem)
				parents[v] = item.Vertex
				i++
			}
		}
		s.Logger.Debug("explored all direct edges")
	}

	return distances, parents
}
