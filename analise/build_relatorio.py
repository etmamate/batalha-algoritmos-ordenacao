"""Gera relatorio/Relatorio_Final.pdf a partir dos CSVs e graficos."""
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, KeepTogether, Preformatted)

F = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Ar", F + r"\arial.ttf"))
pdfmetrics.registerFont(TTFont("Ar-B", F + r"\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Ar-I", F + r"\ariali.ttf"))
pdfmetrics.registerFont(TTFont("Mono", F + r"\consola.ttf"))
pdfmetrics.registerFontFamily("Ar", normal="Ar", bold="Ar-B", italic="Ar-I", boldItalic="Ar-B")

body = ParagraphStyle("b", fontName="Ar", fontSize=10, leading=14, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", fontName="Ar-B", fontSize=15, leading=19, spaceBefore=12, spaceAfter=8, keepWithNext=1,
                    textColor=colors.HexColor("#1f3b6f"))
h2 = ParagraphStyle("h2", keepWithNext=1, fontName="Ar-B", fontSize=12, leading=15, spaceBefore=8, spaceAfter=4)
cap = ParagraphStyle("c", fontName="Ar-I", fontSize=8.5, leading=11, alignment=TA_CENTER, spaceAfter=10)
cell = ParagraphStyle("cell", fontName="Ar", fontSize=8.5, leading=10.5)
code = ParagraphStyle("code", fontName="Mono", fontSize=8, leading=10)
bul = ParagraphStyle("bul", parent=body, leftIndent=14, bulletIndent=4, spaceAfter=2)

d = pd.read_csv("dados/resultados.csv")
ex = pd.read_csv("dados/expoentes_empiricos.csv")
ALGS = ["Bubble Sort", "Insertion Sort", "Selection Sort", "Merge Sort", "Quick Sort"]
TL = {"aleatorio": "Aleatório", "ordenado": "Ordenado", "inverso": "Inverso"}


def P(t, s=body): return Paragraph(t, s)
def B(t): return Paragraph(t, bul, bulletText="•")


def tabela(data, widths=None, header=1, fs=8.5):
    t = Table(data, colWidths=widths, repeatRows=header)
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Ar", fs), ("FONT", (0, 0), (-1, header - 1), "Ar-B", fs),
        ("BACKGROUND", (0, 0), (-1, header - 1), colors.HexColor("#dce6f5")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, header), (-1, -1), "RIGHT"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, header), (-1, -1), [colors.white, colors.HexColor("#f6f8fc")]),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    return t


def fmt_t(x):
    return f"{x:,.3f}".replace(",", ".") if x >= 1 else f"{x:.4f}".replace(".", ",") if x < 0.01 else f"{x:.3f}"


def br(x):  # formato brasileiro
    s = f"{x:,.3f}" if x < 1000 else f"{x:,.1f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def inteiro(x): return f"{int(x):,}".replace(",", ".")


def tab_tempo(tipo):
    ns = [100, 1000, 5000, 10000, 50000, 100000]
    rows = [["Algoritmo"] + [inteiro(n) for n in ns]]
    for a in ALGS:
        r = [a]
        for n in ns:
            q = d[(d.algoritmo == a) & (d.tipo == tipo) & (d.n == n)]
            r.append(br(q.tempo_ms.iloc[0]) if len(q) else "—")
        rows.append(r)
    return tabela(rows, [3.2 * cm] + [2.2 * cm] * 6)


def tab_contagem(tipo, n):
    rows = [["Algoritmo", "Comparações", "Trocas/movimentos", "Memória aux. (B)"]]
    for a in ALGS:
        q = d[(d.algoritmo == a) & (d.tipo == tipo) & (d.n == n)].iloc[0]
        rows.append([a, inteiro(q.comparacoes), inteiro(q.trocas_movimentos), inteiro(q.memoria_aux_bytes)])
    return tabela(rows, [3.4 * cm, 4 * cm, 4.2 * cm, 3.6 * cm])


def img(path, w=17 * cm):
    from PIL import Image as PI
    iw, ih = PI.open(path).size
    return Image(path, width=w, height=w * ih / iw)


def rodape(c, doc):
    c.saveState(); c.setFont("Ar", 8); c.setFillColor(colors.grey)
    c.drawString(2 * cm, 1.2 * cm, "Batalha dos Algoritmos de Ordenação — Projeto e Análise de Algoritmos")
    c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"{doc.page}")
    c.restoreState()


s = []
# ---------- Capa ----------
s += [Spacer(1, 4 * cm),
      P("Projeto Final", ParagraphStyle("t0", fontName="Ar", fontSize=14, alignment=TA_CENTER, spaceAfter=6)),
      P("Batalha dos Algoritmos de Ordenação", ParagraphStyle("t1", fontName="Ar-B", fontSize=26, leading=32,
                                                             alignment=TA_CENTER, textColor=colors.HexColor("#1f3b6f"))),
      Spacer(1, 6),
      P("Análise experimental e assintótica de Bubble, Insertion, Selection, Merge e Quick Sort",
        ParagraphStyle("t2", fontName="Ar-I", fontSize=12, alignment=TA_CENTER, leading=16)),
      Spacer(1, 3 * cm),
      P("<b>Disciplina:</b> Projeto e Análise de Algoritmos<br/><b>Professor:</b> Alexandre Barbosa de Souza<br/>"
        "<b>Data de entrega:</b> 29/11/2026",
        ParagraphStyle("t3", fontName="Ar", fontSize=11, leading=17, alignment=TA_CENTER)),
      Spacer(1, 1.5 * cm),
      tabela([["Integrante", "Algoritmos sob responsabilidade"],
              ["Mateus Cristo da Silva", "Bubble, Insertion, Selection, Merge e Quick Sort"]], [6.5 * cm, 7 * cm]),
      PageBreak()]

# ---------- 1 Introducao ----------
s += [P("1. Introdução", h1),
      P("A ordenação é um dos problemas clássicos da Computação: organizar uma sequência de elementos segundo uma "
        "relação de ordem é etapa preparatória de buscas, junções de bases de dados, compressão e geometria "
        "computacional. Embora todos os algoritmos estudados produzam o mesmo resultado, seu custo cresce de formas "
        "muito diferentes com o tamanho da entrada. Este trabalho implementa cinco algoritmos em Java, mede seu "
        "desempenho sobre os mesmos dados e confronta as medições com a análise assintótica estudada na disciplina."),
      P("<b>Objetivos.</b> (i) implementar cada algoritmo de forma independente, instrumentado para contar "
        "comparações, trocas/movimentos, tempo e memória; (ii) executar um experimento controlado com três "
        "distribuições de entrada e seis tamanhos; (iii) relacionar teoria e prática, discutindo discrepâncias e "
        "<i>trade-offs</i>."),
      P("<b>Algoritmos.</b>"),
      B("<b>Bubble Sort (força bruta).</b> Percorre o vetor trocando pares adjacentes fora de ordem; a cada passada o "
        "maior elemento “flutua” até o fim. Implementamos a variante com parada antecipada quando uma passada "
        "não realiza trocas."),
      B("<b>Insertion Sort (força bruta).</b> Mantém um prefixo ordenado e insere cada novo elemento na posição "
        "correta deslocando os maiores para a direita. É adaptativo e estável."),
      B("<b>Selection Sort (força bruta).</b> A cada iteração seleciona o menor elemento do sufixo e o troca com a "
        "posição corrente; realiza no máximo n−1 trocas, mas sempre n(n−1)/2 comparações."),
      B("<b>Merge Sort (divisão e conquista).</b> Divide o vetor ao meio, ordena recursivamente e intercala as "
        "metades usando um vetor auxiliar de tamanho n. É estável e tem custo previsível."),
      B("<b>Quick Sort (divisão e conquista).</b> Particiona o vetor em torno de um pivô e ordena as partições "
        "recursivamente. Usamos pivô por mediana de três, partição de Lomuto e recursão apenas sobre a menor "
        "partição (profundidade de pilha O(log n)).")]

# ---------- 2 Fundamentacao ----------
s += [P("2. Fundamentação Teórica", h1),
      P("Consideramos o modelo de custo uniforme, contando comparações entre chaves e movimentações de elementos. "
        "A Tabela 1 resume os limites por caso; a justificativa de cada um segue abaixo."),
      tabela([["Algoritmo", "Melhor caso", "Caso médio", "Pior caso", "Espaço extra", "Estável"],
              ["Bubble (c/ parada)", "Ω(n)", "Θ(n²)", "O(n²)", "O(1)", "Sim"],
              ["Insertion", "Ω(n)", "Θ(n²)", "O(n²)", "O(1)", "Sim"],
              ["Selection", "Ω(n²)", "Θ(n²)", "O(n²)", "O(1)", "Não"],
              ["Merge", "Ω(n log n)", "Θ(n log n)", "O(n log n)", "O(n)", "Sim"],
              ["Quick (mediana de 3)", "Ω(n log n)", "Θ(n log n)", "O(n²)*", "O(log n)", "Não"]],
             [3.6 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm, 2.6 * cm, 1.8 * cm]),
      P("Tabela 1 — Complexidades. *O pior caso do Quick Sort ocorre com partições muito desbalanceadas; a mediana "
        "de três torna improvável nas entradas ordenadas e inversas, mas não o elimina.", cap),
      P("<b>Bubble Sort.</b> O laço externo executa até n−1 passadas e a passada i faz n−1−i comparações, somando "
        "n(n−1)/2 = Θ(n²) no pior caso. Com a parada antecipada, uma entrada já ordenada requer uma única passada "
        "(n−1 comparações, nenhuma troca): Ω(n). O número de trocas é igual ao de inversões do vetor: 0 no "
        "melhor caso, n(n−1)/2 no inverso e ≈ n(n−1)/4 em média."),
      P("<b>Insertion Sort.</b> Cada elemento é comparado e deslocado tantas vezes quantas inversões o envolvem. "
        "O custo é Θ(n + I), onde I é o número de inversões: Ω(n) se ordenado, Θ(n²) em média (I ≈ n²/4) e "
        "no pior caso (I = n(n−1)/2, vetor inverso)."),
      P("<b>Selection Sort.</b> A busca do mínimo sempre percorre todo o sufixo, independentemente dos dados; "
        "logo faz exatamente n(n−1)/2 comparações em todos os casos, Θ(n²). Por outro lado faz no máximo n−1 "
        "trocas, o que é vantajoso quando a escrita é cara."),
      P("<b>Merge Sort.</b> A recorrência é T(n) = 2T(n/2) + Θ(n); pelo Teorema Mestre (caso 2), "
        "T(n) = Θ(n log n) em todos os casos. A intercalação exige um vetor auxiliar: Θ(n) de espaço extra. "
        "O número de movimentos é exatamente n log<sub>2</sub> n aproximadamente, independente da entrada."),
      P("<b>Quick Sort.</b> No caso favorável as partições são balanceadas e T(n) = 2T(n/2) + Θ(n) = Θ(n log n). "
        "Com partições de tamanho 0 e n−1, T(n) = T(n−1) + Θ(n) = Θ(n²). Em média, com pivô aleatório, o número "
        "esperado de comparações é ≈ 2n ln n ≈ 1,39 n log<sub>2</sub> n. A recursão sobre a menor partição limita a pilha a "
        "O(log n), evitando <i>stack overflow</i>.")]

# ---------- 3 Metodologia ----------
s += [P("3. Metodologia", h1),
      P("<b>Ambiente.</b> AMD Ryzen 5 5600GT (6 núcleos/12 threads), 15,3 GB de RAM, Windows 11 Home, "
        "Java 21.0.8 (HotSpot 64-bit, parâmetros padrão da JVM), execução em uma única thread."),
      P("<b>Implementação.</b> Todos os algoritmos estendem <font name='Mono'>AbstractSort</font>, que implementa "
        "a interface <font name='Mono'>SortingAlgorithm</font> exigida (<font name='Mono'>sort, getComparisons, "
        "getSwaps, getExecutionTime, isSorted</font>). O tempo é medido com <font name='Mono'>System.nanoTime()</font> "
        "ao redor da ordenação; a memória auxiliar é a diferença de "
        "<font name='Mono'>getThreadAllocatedBytes</font> antes e depois, ou seja, bytes alocados em <i>heap</i> "
        "durante a ordenação (a pilha de recursão não é contabilizada). “Trocas” significa trocas de pares no "
        "Bubble, Selection e Quick, e <i>movimentos</i> (escritas no vetor) no Insertion e no Merge."),
      P("<b>Dados.</b> Vetores de <font name='Mono'>int</font> gerados com semente fixa (42+n), em três "
        "distribuições: aleatório (uniforme em todo o domínio de int), ordenado crescente e inversamente ordenado. "
        "Para cada (tipo, n) todos os algoritmos recebem cópias da <b>mesma</b> entrada. Tamanhos: "
        "n = 100; 1.000; 5.000; 10.000; 50.000; 100.000, sendo os algoritmos O(n²) limitados a 50.000."),
      P("<b>Procedimento.</b> Cada configuração é executada 5 vezes; a primeira (<i>warm-up</i>, compilação JIT) "
        "é descartada e reportam-se a média e o desvio-padrão das 4 restantes. Um <font name='Mono'>System.gc()</font> "
        "precede cada execução. Antes do experimento um teste de sanidade (n = 0, 1, 2, 10, 37) e, em cada "
        "execução, a comparação com <font name='Mono'>Arrays.sort()</font> validam a corretude. Comparações e trocas "
        "são determinísticas; apenas o tempo varia entre execuções. Os dados brutos (incluindo o warm-up) estão em "
        "<font name='Mono'>dados/execucoes_brutas.csv</font>."),
      P("<b>Limitações.</b> O experimento roda em um único computador, sob Windows e sem isolamento de núcleo; "
        "tempos abaixo de ~0,01 ms estão no limite da resolução prática e são ruidosos. A instrumentação (contadores) "
        "acrescenta custo constante por operação, aplicado igualmente a todos.")]

# ---------- 4 Resultados ----------
s += [PageBreak(), P("4. Resultados", h1),
      P("Todas as tabelas abaixo são geradas diretamente de <font name='Mono'>dados/resultados.csv</font>. "
        "Tempos em milissegundos (média de 4 execuções); “—” indica combinação não executada (O(n²) com n &gt; 50.000).")]
for i, t in enumerate(["aleatorio", "ordenado", "inverso"], start=2):
    s += [P(f"4.{i - 1} Tempo de execução — entrada {TL[t].lower()}", h2), tab_tempo(t),
          P(f"Tabela {i} — Tempo médio (ms), entrada {TL[t].lower()}.", cap)]
s += [P("4.4 Comparações, trocas e memória (n = 50.000)", h2)]
for i, t in enumerate(["aleatorio", "ordenado", "inverso"], start=5):
    s += [KeepTogether([P(f"<b>{TL[t]}</b>"), tab_contagem(t, 50000),
                        P(f"Tabela {i} — Contagens e memória auxiliar, n = 50.000, entrada {TL[t].lower()}.", cap)])]
s += [P("4.5 Gráficos (escala log-log)", h2),
      img("graficos/tempo.png"), P("Figura 1 — Tempo médio de execução × n.", cap),
      img("graficos/comparacoes.png"), P("Figura 2 — Número de comparações × n.", cap),
      img("graficos/trocas.png"), P("Figura 3 — Número de trocas/movimentos × n. Valores nulos foram "
                                    "plotados em 1 por limitação da escala log.", cap),
      img("graficos/memoria.png", 10 * cm),
      P("Figura 4 — Memória auxiliar alocada em heap (n = 50.000, entrada aleatória). Apenas o Merge Sort aloca "
        "(≈ 4n bytes = 195 KiB); os demais são in-place.", cap)]
ex_rows = [["Algoritmo", "Tipo", "Expoente (tempo)", "Expoente (comparações)"]]
for _, r in ex.iterrows():
    ex_rows.append([r.algoritmo, TL[r.tipo], f"{r.expoente_tempo:.2f}".replace(".", ","),
                    f"{r.expoente_comparacoes:.2f}".replace(".", ",")])
s += [P("4.6 Expoente empírico", h2),
      P("Ajustando T ∝ n<super>k</super> entre n = 5.000 e n = 50.000, k = log(T(50.000)/T(5.000))/log(10). Para n log n o "
        "valor esperado nesse intervalo é ≈ 1,08–1,10; para n², k = 2."),
      tabela(ex_rows, [3.8 * cm, 3 * cm, 4 * cm, 4.6 * cm]),
      P("Tabela 8 — Expoentes empíricos (arquivo dados/expoentes_empiricos.csv).", cap)]

# ---------- 5 Discussao ----------
q = lambda a, t, n, c: d[(d.algoritmo == a) & (d.tipo == t) & (d.n == n)][c].iloc[0]
s += [PageBreak(), P("5. Discussão", h1),
      P("<b>Teoria × prática.</b> As contagens de comparações confirmam a análise com grande precisão: para "
        "Selection Sort, a contagem é exatamente n(n−1)/2 (1.249.975.000 para n = 50.000) nos três tipos de entrada; "
        "o Bubble e o Insertion no caso inverso fazem os mesmos 1.249.975.000 comparações e ≈ n²/2 trocas/"
        "movimentos; no caso aleatório, trocas ≈ n²/4 (626 milhões), como previsto pelo número esperado de inversões. "
        "O expoente empírico de comparações é 2,00 para todos os O(n²) (exceto os casos adaptativos "
        "ordenados, 1,00) e ≈ 1,1 para Merge e Quick, compatível com n log n."),
      P("<b>Ganho assintótico.</b> Para n = 50.000 aleatório, Merge Sort levou "
        f"{br(q('Merge Sort', 'aleatorio', 50000, 'tempo_ms'))} ms e Quick Sort "
        f"{br(q('Quick Sort', 'aleatorio', 50000, 'tempo_ms'))} ms, contra "
        f"{br(q('Insertion Sort', 'aleatorio', 50000, 'tempo_ms'))} ms do Insertion (o melhor O(n²)) e "
        f"{br(q('Bubble Sort', 'aleatorio', 50000, 'tempo_ms'))} ms do Bubble: uma diferença de duas a três ordens "
        "de grandeza que se amplia com n, como esperado pela razão n/log n."),
      P("<b>Discrepâncias e explicações.</b>"),
      B("<b>Bubble Sort aleatório com expoente 2,40 (e não 2).</b> O número de comparações cresce com expoente 2,00, "
        "mas o tempo cresce mais rápido. Além disso, o Bubble é ≈ 2× <i>mais lento</i> no caso aleatório "
        f"({br(q('Bubble Sort', 'aleatorio', 50000, 'tempo_ms'))} ms) do que no inverso "
        f"({br(q('Bubble Sort', 'inverso', 50000, 'tempo_ms'))} ms), embora o inverso faça o dobro de trocas. "
        "A causa mais provável é a <b>previsão de desvio</b> da CPU: no vetor inverso o resultado de "
        "<font name='Mono'>a[j] &gt; a[j+1]</font> é sempre o mesmo e o desvio é perfeitamente previsto; no "
        "aleatório ele é imprevisível e cada erro custa dezenas de ciclos. Esse custo, que a análise "
        "assintótica ignora, só aparece quando n é grande o suficiente para que o termo n² domine. "
        "(Hipótese coerente com os dados, mas não verificada com contadores de hardware.)"),
      B("<b>Insertion × Selection × Bubble.</b> Embora os três sejam Θ(n²), o Insertion foi o mais rápido no "
        "caso aleatório (≈ n²/4 comparações contra ≈ n²/2 dos outros) e o Selection superou o Bubble por não "
        "escrever na memória a cada passo. No caso inverso o Insertion (pior caso) ficou atrás do Selection, "
        "pois executa ≈ n²/2 comparações <i>e</i> ≈ n²/2 deslocamentos."),
      B("<b>Casos ordenados.</b> Bubble (com parada antecipada) e Insertion rodam em tempo linear "
        f"({br(q('Bubble Sort', 'ordenado', 50000, 'tempo_ms'))} ms e "
        f"{br(q('Insertion Sort', 'ordenado', 50000, 'tempo_ms'))} ms para n = 50.000), melhores que Merge e Quick; "
        f"o Selection permanece quadrático ({br(q('Selection Sort', 'ordenado', 50000, 'tempo_ms'))} ms) por não "
        "ser adaptativo. Isso ilustra a diferença entre Ω(n) e Ω(n²)."),
      B("<b>Quick Sort × Merge Sort.</b> Ambos seguem n log n, mas o Quick foi ≈ 1,5× mais rápido no caso aleatório, "
        "apesar de fazer mais comparações em alguns casos (e.g., 3,1 milhões no inverso contra 0,8 milhão do Merge, "
        "n = 100.000). O Quick opera in-place com acesso sequencial e menos escritas; o Merge copia o vetor "
        "para o auxiliar a cada intercalação. O Quick não degenerou nas entradas ordenada/inversa graças à "
        "mediana de três; sem ela (pivô no extremo) esses casos seriam Θ(n²) com recursão profunda."),
      B("<b>Ruído em tempos muito pequenos.</b> Para n ≤ 1.000 o desvio-padrão é da ordem da própria média "
        "(e.g., Bubble n=1.000: 0,76 ± 0,41 ms), pois o código ainda é parcialmente interpretado/compilado "
        "pelo JIT e a duração é de microssegundos; as conclusões comparativas são mais confiáveis para n ≥ 5.000."),
      P("<b>Trade-offs.</b>", body),
      tabela([["Critério", "Melhor escolha", "Observação"],
              ["Tempo, uso geral", "Quick Sort", "Mais rápido na prática; pior caso O(n²) exige pivô cuidadoso"],
              ["Tempo garantido / estabilidade", "Merge Sort", "Θ(n log n) sempre e estável; custa O(n) de memória"],
              ["Memória mínima + simplicidade", "Insertion Sort", "In-place, estável, ótimo para n pequeno ou quase ordenado"],
              ["Poucas escritas", "Selection Sort", "No máximo n−1 trocas (e.g., 49.994 contra 626 milhões do Bubble)"],
              ["Uso prático", "Evitar Bubble Sort", "Pior desempenho em quase todos os cenários; didático"]],
             [4.4 * cm, 3.4 * cm, 9.2 * cm], fs=8.5)]

# ---------- 6 Conclusao ----------
s += [P("6. Conclusão", h1),
      P("O experimento confirmou, com contagens exatas de operações e tempos medidos, que a escolha do algoritmo "
        "importa mais que qualquer otimização de baixo nível: para n = 50.000, os algoritmos n log n foram de "
        "100 a 450 vezes mais rápidos que os O(n²) em dados aleatórios. Os resultados também mostraram que a "
        "notação assintótica descreve o <i>crescimento</i>, mas não as constantes: o comportamento da CPU "
        "(previsão de desvios, cache) alterou a ordem relativa entre algoritmos de mesma classe, e a adaptatividade "
        "(Insertion/Bubble em dados ordenados) pode vencer algoritmos assintoticamente superiores."),
      P("<b>Recomendações.</b> Para uso geral, Quick Sort com pivô por mediana de três (ou introsort) ou Merge Sort "
        "quando estabilidade e pior caso garantido forem requisitos; Insertion Sort para vetores pequenos ou "
        "quase ordenados (base dos algoritmos híbridos como Timsort); evitar Bubble Sort."),
      P("<b>Trabalhos futuros.</b> (i) incluir Heap Sort, Shell Sort e Timsort/<font name='Mono'>Arrays.sort</font>; "
        "(ii) variar a semente e usar mais repetições com intervalos de confiança; (iii) testar entradas "
        "quase ordenadas e com muitas chaves repetidas; (iv) usar JMH para medições mais robustas e contadores "
        "de hardware para validar a hipótese de previsão de desvios; (v) analisar também o efeito de cache e de "
        "híbridos (Quick/Merge com corte para Insertion)."),
      P("Referências", h2),
      P("CORMEN, T. H. et al. <i>Algoritmos: Teoria e Prática</i>. 3. ed. Elsevier, 2012.<br/>"
        "SEDGEWICK, R.; WAYNE, K. <i>Algorithms</i>. 4th ed. Addison-Wesley, 2011.<br/>"
        "KNUTH, D. E. <i>The Art of Computer Programming, Vol. 3: Sorting and Searching</i>. 2nd ed. Addison-Wesley, 1998.")]

import os
os.makedirs("relatorio", exist_ok=True)
SimpleDocTemplate("relatorio/Relatorio_Final.pdf", pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                  topMargin=2 * cm, bottomMargin=2 * cm,
                  title="Batalha dos Algoritmos de Ordenação", author="Grupo").build(
    s, onFirstPage=lambda c, dd: None, onLaterPages=rodape)
print("ok")
