import os
from graph import Graph
from cc import CC
from bfs import BFS
from cycle import Cycle


def vertex_from_position(row: int, col: int, size: int = 3) -> int:
    return row * size + col


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, "..", "dados", "entrada.txt")

    graph = Graph.from_file(input_path)

    print("=== LISTA DE ADJACÊNCIA ===")
    print(graph)
    print()

    print("=== COMPONENTES CONEXAS ===")
    cc = CC(graph)
    print(f"Quantidade de componentes conexas: {cc.count}")
    for component_id in range(cc.count):
        vertices = cc.component_vertices(component_id)
        print(f"Vértices da componente {component_id}: {' '.join(map(str, vertices))}")
    print()

    print("=== DISTÂNCIA MÍNIMA ===")
    origem = vertex_from_position(0, 0)   # (0,0) -> 0
    destino = vertex_from_position(2, 2)  # (2,2) -> 8

    bfs = BFS(graph, origem)
    distancia = bfs.distance_to(destino)

    if distancia != -1:
        caminho = bfs.path_to(destino)
        print(f"Distância mínima entre (0,0) e (2,2): {distancia}")
        print(f"Caminho mínimo: {' -> '.join(map(str, caminho))}")
    else:
        print("Não existe caminho entre (0,0) e (2,2).")
    print()

    print("=== CICLO NO GRAFO ===")
    cycle = Cycle(graph)

    if cycle.has_cycle():
        print("O grafo possui ciclo: Sim")
        print(f"Um ciclo encontrado: {' '.join(map(str, cycle.get_cycle()))}")
    else:
        print("O grafo possui ciclo: Não")
    print()

    print("=== COMPLEXIDADE ===")
    print("Componentes conexas (DFS):")
    print("  Tempo: O(V + E)")
    print("  Espaço: O(V)")
    print()
    print("Distância mínima (BFS):")
    print("  Tempo: O(V + E)")
    print("  Espaço: O(V)")
    print()
    print("Detecção de ciclo (DFS):")
    print("  Tempo: O(V + E)")
    print("  Espaço: O(V)")


if __name__ == "__main__":
    main()