class Cycle:
    def __init__(self, graph):
        self.marked = [False] * graph.V
        self.edge_to = [-1] * graph.V
        self.cycle_path = None

        for v in range(graph.V):
            if not self.marked[v] and self.cycle_path is None:
                self._dfs(graph, v, -1)

    def _dfs(self, graph, v, parent):
        self.marked[v] = True

        for w in graph.adjacent(v):
            if self.cycle_path is not None:
                return

            if not self.marked[w]:
                self.edge_to[w] = v
                self._dfs(graph, w, v)
            elif w != parent:
                self.cycle_path = self._build_cycle(v, w)
                return

    def _build_cycle(self, v, w):
        path_v = []
        x = v
        while x != -1:
            path_v.append(x)
            x = self.edge_to[x]

        path_w = []
        y = w
        while y != -1:
            path_w.append(y)
            y = self.edge_to[y]

        set_path_w = set(path_w)
        lca = next(node for node in path_v if node in set_path_w)

        part1 = []
        x = v
        while x != lca:
            part1.append(x)
            x = self.edge_to[x]
        part1.append(lca)

        part2 = []
        y = w
        while y != lca:
            part2.append(y)
            y = self.edge_to[y]

        cycle = part1 + part2[::-1]
        cycle.append(v)
        return cycle

    def has_cycle(self):
        return self.cycle_path is not None

    def get_cycle(self):
        return self.cycle_path