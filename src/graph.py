class Graph:
    def __init__(self, vertices: int):
        self.V = vertices
        self.E = 0
        self.adj = [[] for _ in range(vertices)]

    def add_edge(self, v: int, w: int) -> None:
        self.adj[v].append(w)
        self.adj[w].append(v)
        self.E += 1

    def adjacent(self, v: int):
        return self.adj[v]

    def __str__(self) -> str:
        linhas = []
        for v in range(self.V):
            # ordem reversa para bater com a saída esperada do enunciado
            vizinhos = " ".join(map(str, reversed(self.adj[v])))
            linhas.append(f"{v}: {vizinhos}")
        return "\n".join(linhas)

    @classmethod
    def from_file(cls, filepath: str):
        with open(filepath, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]

        V = int(lines[0])
        E = int(lines[1])

        graph = cls(V)

        for i in range(2, 2 + E):
            v, w = map(int, lines[i].split())
            graph.add_edge(v, w)

        return graph