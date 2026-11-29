"""Gera slides/Apresentacao.pptx."""
import os
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

d = pd.read_csv("dados/resultados.csv")
q = lambda a, t, n, c: d[(d.algoritmo == a) & (d.tipo == t) & (d.n == n)][c].iloc[0]
br = lambda x: f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
INT = lambda x: f"{int(x):,}".replace(",", ".")

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
AZUL = RGBColor(0x1F, 0x3B, 0x6F)
blank = prs.slide_layouts[6]


def slide(titulo, bullets=None, img=None, img_w=7.6, notas=None, bsize=20):
    s = prs.slides.add_slide(blank)
    bar = s.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(1.1))
    bar.fill.solid(); bar.fill.fore_color.rgb = AZUL; bar.line.fill.background()
    tf = bar.text_frame; tf.text = titulo
    p = tf.paragraphs[0]; p.font.size = Pt(30); p.font.bold = True; p.font.color.rgb = RGBColor(255, 255, 255)
    tf.margin_left = Inches(0.5)
    if bullets:
        w = 5.6 if img else 12.3
        tb = s.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(w), Inches(5.6))
        tf = tb.text_frame; tf.word_wrap = True
        for i, b in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = "• " + b; p.font.size = Pt(bsize); p.space_after = Pt(10)
    if img:
        s.shapes.add_picture(img, Inches(13.0 - img_w), Inches(1.5), width=Inches(img_w))
    if notas:
        s.notes_slide.notes_text_frame.text = notas
    return s


# Titulo
s = prs.slides.add_slide(blank)
bg = s.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = AZUL; bg.line.fill.background()
tb = s.shapes.add_textbox(Inches(0.8), Inches(2.3), Inches(11.7), Inches(3))
tf = tb.text_frame; tf.word_wrap = True
tf.text = "Batalha dos Algoritmos de Ordenação"
tf.paragraphs[0].font.size = Pt(48); tf.paragraphs[0].font.bold = True; tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
for t, sz in [("Projeto e Análise de Algoritmos — Prof. Alexandre Barbosa de Souza", 22),
              ("Bubble · Insertion · Selection · Merge · Quick", 22), ("Mateus Cristo da Silva", 20)]:
    p = tf.add_paragraph(); p.text = t; p.font.size = Pt(sz); p.font.color.rgb = RGBColor(0xDC, 0xE6, 0xF5)

slide("Metodologia", [
    "5 algoritmos em Java, interface SortingAlgorithm comum (comparações, trocas, tempo, isSorted)",
    "Dados: aleatório, ordenado, inverso — mesma entrada para todos (semente fixa)",
    "n = 100 … 100.000 (O(n²) até 50.000)",
    "5 execuções, descarta a 1ª (warm-up JIT), média das 4 restantes",
    "Validação contra Arrays.sort() em toda execução",
    "Ambiente: Ryzen 5 5600GT, 15,3 GB, Java 21, Windows 11"])

# Slides individuais
ind = [
    ("Bubble Sort", "Bubble Sort", ["Troca pares adjacentes; maior elemento “flutua” ao fim; parada antecipada",
        "Teoria: Ω(n), Θ(n²), O(n²); espaço O(1); estável", "Trocas = nº de inversões"],
     lambda: [f"n=50.000 aleatório: {br(q('Bubble Sort','aleatorio',50000,'tempo_ms'))} ms (o mais lento)",
              f"Inverso: {br(q('Bubble Sort','inverso',50000,'tempo_ms'))} ms — metade do tempo, mesmo com 2× mais trocas (previsão de desvio)",
              f"Ordenado: {br(q('Bubble Sort','ordenado',50000,'tempo_ms'))} ms (linear)"]),
    ("Insertion Sort", "Insertion Sort", ["Insere cada elemento no prefixo já ordenado, deslocando os maiores",
        "Teoria: Ω(n), Θ(n²), O(n²); in-place; estável; custo Θ(n + inversões)"],
     lambda: [f"Aleatório 50.000: {br(q('Insertion Sort','aleatorio',50000,'tempo_ms'))} ms — melhor dos O(n²)",
              f"Ordenado: {br(q('Insertion Sort','ordenado',50000,'tempo_ms'))} ms (adaptativo)",
              f"Inverso: {br(q('Insertion Sort','inverso',50000,'tempo_ms'))} ms (pior caso, n²/2 deslocamentos)"]),
    ("Selection Sort", "Selection Sort", ["Seleciona o mínimo do sufixo e troca com a posição atual",
        "Teoria: Θ(n²) em todos os casos; in-place; não estável", "No máximo n−1 trocas"],
     lambda: [f"Comparações = n(n−1)/2 sempre: {INT(q('Selection Sort','aleatorio',50000,'comparacoes'))}",
              f"Só {INT(q('Selection Sort','aleatorio',50000,'trocas_movimentos'))} trocas vs {INT(q('Bubble Sort','aleatorio',50000,'trocas_movimentos'))} do Bubble",
              f"Ordenado continua lento: {br(q('Selection Sort','ordenado',50000,'tempo_ms'))} ms (não adaptativo)"]),
    ("Merge Sort", "Merge Sort", ["Divide ao meio, ordena recursivamente, intercala",
        "T(n)=2T(n/2)+Θ(n) ⇒ Θ(n log n) em todos os casos", "Espaço extra Θ(n); estável"],
     lambda: [f"n=100.000 aleatório: {br(q('Merge Sort','aleatorio',100000,'tempo_ms'))} ms",
              f"Memória auxiliar medida: {INT(q('Merge Sort','aleatorio',100000,'memoria_aux_bytes'))} B (≈ 4n)",
              "Tempo quase igual nos 3 tipos de entrada: previsível"]),
    ("Quick Sort", "Quick Sort", ["Particiona em torno do pivô (mediana de 3, Lomuto), recursão na menor parte",
        "Θ(n log n) médio; pior caso O(n²); espaço O(log n)", "Não estável"],
     lambda: [f"n=100.000 aleatório: {br(q('Quick Sort','aleatorio',100000,'tempo_ms'))} ms — o mais rápido",
              "≈ 1,5× mais rápido que o Merge, in-place (0 B em heap)",
              "Não degenerou em ordenado/inverso graças à mediana de três"]),
]
for titulo, alg, teoria, obs in ind:
    slide(titulo, ["Estrutura/teoria:"] + teoria + ["Observações medidas:"] + obs(), bsize=19)

slide("Resultados — tempo (log-log)", ["Retas de inclinação ≈ 2 (O(n²)) e ≈ 1 (n log n)",
                                       "Ordenado: Bubble/Insertion lineares; Selection continua quadrático"],
      img="graficos/tempo.png", img_w=12.3).shapes[-1].top = Inches(3.0)
slide("Resultados — comparações", ["Teoria confirmada com contagens exatas",
                                   "Expoente ≈ 2,00 (O(n²)) e ≈ 1,1 (n log n)"], img="graficos/comparacoes.png", img_w=12.3).shapes[-1].top = Inches(3.0)
slide("Resultados — trocas/movimentos e memória", img="graficos/trocas.png", img_w=7.2)
prs.slides[-1].shapes.add_picture("graficos/memoria.png", Inches(7.9), Inches(1.5), width=Inches(5.0))

slide("Teoria × prática", [
    "Contagens de operações batem com a análise (Selection = n(n−1)/2 exato)",
    "Bubble aleatório: expoente de tempo 2,40 > 2 — previsão de desvio da CPU (hipótese)",
    "Quick > Merge na prática: in-place, menos escritas; Merge: tempo garantido e estável",
    "Adaptatividade: Insertion/Bubble vencem em dados ordenados",
    "n ≤ 1.000: ruído alto (JIT, µs) — conclusões mais seguras para n ≥ 5.000"])
slide("Conclusões e recomendações", [
    "n=50.000 aleatório: algoritmos n log n foram 100× a 450× mais rápidos",
    "Uso geral: Quick Sort (mediana de 3) ou Merge Sort (estável, pior caso garantido)",
    "Poucos dados / quase ordenado: Insertion Sort; evitar Bubble Sort",
    "Futuro: Heap/Shell/Timsort, JMH, mais sementes, dados quase ordenados"])

os.makedirs("slides", exist_ok=True)
prs.save("slides/Apresentacao.pptx")
print("ok")
