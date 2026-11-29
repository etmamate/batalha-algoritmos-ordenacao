"""Gera graficos log-log e tabelas a partir de dados/resultados.csv."""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("dados/resultados.csv")
TIPOS = {"aleatorio": "Aleatório", "ordenado": "Ordenado", "inverso": "Inverso"}
CORES = {"Bubble Sort": "#d62728", "Insertion Sort": "#ff7f0e", "Selection Sort": "#8c564b",
         "Merge Sort": "#1f77b4", "Quick Sort": "#2ca02c"}


def plot(coluna, ylabel, nome, titulo):
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
    for ax, (t, tl) in zip(axs, TIPOS.items()):
        for alg, g in df[df.tipo == t].groupby("algoritmo"):
            g = g.sort_values("n")
            y = g[coluna].clip(lower=1e-4 if coluna == "tempo_ms" else 1)
            ax.plot(g.n, y, marker="o", ms=4, label=alg, color=CORES[alg])
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_title(tl); ax.set_xlabel("n"); ax.grid(True, which="both", alpha=.3)
    axs[0].set_ylabel(ylabel)
    axs[0].legend(fontsize=8)
    fig.suptitle(titulo)
    fig.tight_layout()
    fig.savefig(f"graficos/{nome}.png", dpi=150)
    plt.close(fig)


plot("tempo_ms", "Tempo médio (ms)", "tempo", "Tempo de execução (escala log-log)")
plot("comparacoes", "Comparações", "comparacoes", "Número de comparações (escala log-log)")
plot("trocas_movimentos", "Trocas / movimentos", "trocas", "Número de trocas/movimentos (escala log-log)")

# memoria: apenas n=100000 para n log n e 50000 para todos
fig, ax = plt.subplots(figsize=(7, 4))
m = df[(df.tipo == "aleatorio") & (df.n == 50000)].set_index("algoritmo")["memoria_aux_bytes"] / 1024
m.plot.bar(ax=ax, color=[CORES[a] for a in m.index])
ax.set_ylabel("Memória auxiliar alocada (KiB)"); ax.set_xlabel("")
ax.set_title("Memória auxiliar em heap (n = 50.000, aleatório)")
plt.xticks(rotation=20); fig.tight_layout(); fig.savefig("graficos/memoria.png", dpi=150)
plt.close(fig)

# Inclinacao log-log (expoente empirico) entre n=5000 e n=50000, tempo
rows = []
for (alg, t), g in df.groupby(["algoritmo", "tipo"]):
    a = g[g.n == 5000]; b = g[g.n == 50000]
    if len(a) and len(b):
        ta, tb = max(a.tempo_ms.iloc[0], 1e-4), max(b.tempo_ms.iloc[0], 1e-4)
        ca, cb = a.comparacoes.iloc[0], b.comparacoes.iloc[0]
        rows.append((alg, t, np.log(tb / ta) / np.log(10), np.log(cb / ca) / np.log(10)))
pd.DataFrame(rows, columns=["algoritmo", "tipo", "expoente_tempo", "expoente_comparacoes"]) \
    .round(2).to_csv("dados/expoentes_empiricos.csv", index=False)
print(pd.read_csv("dados/expoentes_empiricos.csv").to_string())
