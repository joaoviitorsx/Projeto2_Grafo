class CC:
    def __init__(self, graph):
        self.marked = [False] * graph.V
        self.id = [-1] * graph.V
        self.count = 0

        for v in range(graph.V):
            if not self.marked[v]:
                self._dfs(graph, v)
                self.count += 1

    def _dfs(self, graph, v):
        self.marked[v] = True
        self.id[v] = self.count

        for w in graph.adjacent(v):
            if not self.marked[w]:
                self._dfs(graph, w)

    def connected(self, v, w):
        return self.id[v] == self.id[w]

    def component_vertices(self, component_id):
        return [v for v in range(len(self.id)) if self.id[v] == component_id]