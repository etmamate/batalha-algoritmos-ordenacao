public class QuickSort extends AbstractSort {
    public String getName() { return "Quick Sort"; }
    public String getComplexity() { return "O(n log n)"; }

    /** Pivo = mediana de tres; recursao so na menor particao (pilha O(log n)). */
    @Override
    protected void doSort(int[] a) { sort(a, 0, a.length - 1); }

    private void sort(int[] a, int lo, int hi) {
        while (lo < hi) {
            int p = partition(a, lo, hi);
            if (p - lo < hi - p) { sort(a, lo, p - 1); lo = p + 1; }
            else { sort(a, p + 1, hi); hi = p - 1; }
        }
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
        swaps++;
    }

    private int partition(int[] a, int lo, int hi) {
        int mid = (lo + hi) >>> 1;
        comparisons++; if (a[mid] < a[lo]) swap(a, mid, lo);
        comparisons++; if (a[hi] < a[lo]) swap(a, hi, lo);
        comparisons++; if (a[hi] < a[mid]) swap(a, hi, mid);
        swap(a, mid, hi); // pivo (mediana) vai para o fim
        int pivo = a[hi], i = lo;
        for (int j = lo; j < hi; j++) {
            comparisons++;
            if (a[j] < pivo) { if (i != j) swap(a, i, j); i++; }
        }
        swap(a, i, hi);
        return i;
    }
}
