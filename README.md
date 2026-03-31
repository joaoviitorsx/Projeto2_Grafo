# Trabalho Prático 2 - Grafo do Cavalo 3x3

## Descrição
Este projeto implementa, em Python, a modelagem do grafo do cavalo em um tabuleiro de xadrez 3x3.

Cada casa do tabuleiro é representada por um vértice, e existe uma aresta entre duas casas quando o cavalo pode se mover entre elas em um único lance.

## Funcionalidades
- Leitura do grafo a partir de arquivo no formato algs4
- Impressão da lista de adjacência
- Identificação das componentes conexas
- Cálculo da distância mínima entre (0,0) e (2,2)
- Verificação da existência de ciclo
- Exibição de um ciclo encontrado
- Análise de complexidade dos algoritmos

## Estrutura
- `dados/entrada.txt`: arquivo de entrada com o grafo
- `src/graph.py`: estrutura do grafo
- `src/cc.py`: componentes conexas
- `src/bfs.py`: distância mínima
- `src/cycle.py`: detecção de ciclo
- `src/main.py`: programa principal

## Como executar
No terminal, dentro da pasta do projeto:

```bash
python src/main.py
```

## Formato da entrada

O arquivo `entrada.txt` segue o padrão:

```
número de vértices
número de arestas
pares de vértices representando cada aresta
```

## Observações

A lista de arestas foi construída manualmente para representar o grafo do cavalo em um tabuleiro 3x3.

Como o professor exigiu explicitamente a estrutura do projeto e o `main.py` como ponto de entrada, essa organização é mantida conforme as especificações da avaliação.

## Apresentação em Vídeo

[Assista à apresentação do projeto aqui](https://youtu.be/gAccLpTc2g8)
