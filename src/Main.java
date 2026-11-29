import java.io.*;
import java.util.*;

public class Main {
    static final int[] TAMANHOS = {100, 1000, 5000, 10000, 50000, 100000};
    static final int LIMITE_QUADRATICO = 50000;
    static final int EXECUCOES = 5; // a primeira (warm-up) e descartada
    static final String[] TIPOS = {"aleatorio", "ordenado", "inverso"};

    static int[] gerar(String tipo, int n, long seed) {
        int[] a = new int[n];
        Random r = new Random(seed);
        for (int i = 0; i < n; i++) a[i] = r.nextInt();
        if (tipo.equals("ordenado")) {
            Arrays.sort(a);
        } else if (tipo.equals("inverso")) {
            Arrays.sort(a);
            for (int i = 0; i < n / 2; i++) { int t = a[i]; a[i] = a[n - 1 - i]; a[n - 1 - i] = t; }
        }
        return a;
    }

    /** Teste de sanidade com n pequeno contra Arrays.sort. */
    static void sanidade(AbstractSort[] algs) {
        Random r = new Random(1);
        for (AbstractSort s : algs) {
            for (int n : new int[]{0, 1, 2, 10, 37}) {
                for (String tipo : TIPOS) {
                    int[] a = gerar(tipo, n, r.nextLong());
                    int[] ref = a.clone();
                    Arrays.sort(ref);
                    s.sort(a);
                    if (!s.isSorted(a) || !Arrays.equals(a, ref))
                        throw new IllegalStateException("FALHA " + s.getName() + " n=" + n + " " + tipo);
                }
            }
        }
        System.out.println("Teste de sanidade (n=0..37) OK para todos os algoritmos.");
    }

    public static void main(String[] args) throws IOException {
        AbstractSort[] algs = { new BubbleSort(), new InsertionSort(), new SelectionSort(),
                                new MergeSort(), new QuickSort() };
        sanidade(algs);
        new File("dados").mkdirs();
        try (PrintWriter csv = new PrintWriter("dados/resultados.csv");
             PrintWriter raw = new PrintWriter("dados/execucoes_brutas.csv")) {
            csv.println("algoritmo,complexidade,tipo,n,comparacoes,trocas_movimentos,tempo_ms,tempo_desvio_ms,memoria_aux_bytes");
            raw.println("algoritmo,tipo,n,execucao,descartada_warmup,comparacoes,trocas_movimentos,tempo_ns,memoria_aux_bytes");
            for (String tipo : TIPOS) {
                for (int n : TAMANHOS) {
                    int[] base = gerar(tipo, n, 42L + n);
                    int[] ref = base.clone();
                    Arrays.sort(ref);
                    for (AbstractSort s : algs) {
                        if (s.getComplexity().equals("O(n^2)") && n > LIMITE_QUADRATICO) continue;
                        double sumT = 0, sumT2 = 0;
                        long cmp = 0, swp = 0, mem = 0;
                        int k = 0;
                        for (int e = 1; e <= EXECUCOES; e++) {
                            int[] a = base.clone();
                            System.gc();
                            s.sort(a);
                            if (!s.isSorted(a) || !Arrays.equals(a, ref))
                                throw new IllegalStateException("Resultado invalido: " + s.getName());
                            raw.printf(Locale.US, "%s,%s,%d,%d,%s,%d,%d,%d,%d%n", s.getName(), tipo, n, e,
                                e == 1, s.getComparisons(), s.getSwaps(), s.getExecutionTime(), s.getAllocatedBytes());
                            if (e == 1) continue; // descarta warm-up
                            double ms = s.getExecutionTime() / 1e6;
                            sumT += ms;
                            sumT2 += ms * ms;
                            k++;
                            cmp = s.getComparisons();
                            swp = s.getSwaps();
                            mem = s.getAllocatedBytes();
                        }
                        double mean = sumT / k;
                        double sd = Math.sqrt(Math.max(0, sumT2 / k - mean * mean));
                        csv.printf(Locale.US, "%s,%s,%s,%d,%d,%d,%.4f,%.4f,%d%n", s.getName(),
                            s.getComplexity(), tipo, n, cmp, swp, mean, sd, mem);
                        csv.flush();
                        raw.flush();
                        System.out.printf(Locale.US, "%-15s %-9s n=%-6d %12.3f ms%n", s.getName(), tipo, n, mean);
                    }
                }
            }
        }
        System.out.println("Concluido. Arquivos em dados/");
    }
}
