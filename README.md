# Batalha dos Algoritmos de Ordenação

Projeto Final — Projeto e Análise de Algoritmos (Prof. Alexandre Barbosa de Souza).
Implementação em Java de Bubble, Insertion, Selection, Merge e Quick Sort, com experimento comparativo
(tempo, comparações, trocas/movimentos e memória) sobre dados aleatórios, ordenados e inversos.

## Estrutura

```
src/        código-fonte Java
  SortingAlgorithm.java   interface padrão exigida
  AbstractSort.java       contadores, cronômetro (nanoTime), memória alocada, isSorted
  BubbleSort / InsertionSort / SelectionSort / MergeSort / QuickSort .java
  Main.java               experimento: mesmos dados para todos, 5 execuções (descarta a 1ª)
analise/    scripts Python (gráficos, relatório, slides)
dados/      resultados.csv (médias), execucoes_brutas.csv (todas as execuções), expoentes_empiricos.csv
graficos/   PNGs log-log
relatorio/  Relatorio_Final.pdf
slides/     Apresentacao.pptx
```

## Como executar

Requisitos: JDK 17+ (testado com Java 21).

```bash
javac -d out src/*.java
java -cp out Main
```

Executar a partir da raiz do projeto: os CSVs são gravados em `dados/`. Tempo total ≈ 1–2 min.
O programa valida cada ordenação contra `Arrays.sort()` e interrompe com erro se houver divergência.

### Regenerar gráficos, relatório e slides (opcional)

```bash
pip install pandas matplotlib reportlab python-pptx pillow
python analise/graficos.py
python analise/build_relatorio.py
python analise/build_slides.py
```

## Parâmetros do experimento

- n = 100; 1.000; 5.000; 10.000; 50.000; 100.000 (algoritmos O(n²) apenas até 50.000)
- 5 execuções por configuração; a primeira (warm-up) é descartada; média das 4 restantes
- Dados com semente fixa (42+n); todos os algoritmos recebem a mesma entrada
- "Trocas" = trocas de pares (Bubble, Selection, Quick) ou movimentos/escritas (Insertion, Merge)
- Memória = bytes alocados em heap durante a ordenação (`ThreadMXBean.getThreadAllocatedBytes`)

## Autoria

| Integrante | Responsabilidade |
|---|---|
| Mateus Cristo da Silva | Todos os algoritmos (Bubble, Insertion, Selection, Merge e Quick Sort), experimento, relatório e slides |
