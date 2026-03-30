from collections import deque


class BFS:
    def __init__(self, graph, source: int):
        self.source = source
        self.marked = [False] * graph.V
        self.dist_to = [-1] * graph.V
        self.edge_to = [-1] * graph.V

        self._bfs(graph, source)

    def _bfs(self, graph, source: int):
        queue = deque()
        self.marked[source] = True
        self.dist_to[source] = 0
        queue.append(source)

        while queue:
            v = queue.popleft()
            for w in graph.adjacent(v):
                if not self.marked[w]:
                    self.marked[w] = True
                    self.edge_to[w] = v
                    self.dist_to[w] = self.dist_to[v] + 1
                    queue.append(w)

    def distance_to(self, v: int) -> int:
        return self.dist_to[v]

    def path_to(self, v: int):
        if not self.marked[v]:
            return None

        path = []
        current = v
        while current != self.source:
            path.append(current)
            current = self.edge_to[current]
        path.append(self.source)
        path.reverse()
        return path