public class MergeSort extends AbstractSort {
    public String getName() { return "Merge Sort"; }
    public String getComplexity() { return "O(n log n)"; }

    /** "swaps" = movimentos (escritas no vetor durante a intercalacao). */
    @Override
    protected void doSort(int[] a) {
        if (a.length < 2) return;
        int[] aux = new int[a.length]; // memoria auxiliar O(n), alocada uma unica vez
        sort(a, aux, 0, a.length - 1);
    }

    private void sort(int[] a, int[] aux, int lo, int hi) {
        if (lo >= hi) return;
        int mid = (lo + hi) >>> 1;
        sort(a, aux, lo, mid);
        sort(a, aux, mid + 1, hi);
        merge(a, aux, lo, mid, hi);
    }

    private void merge(int[] a, int[] aux, int lo, int mid, int hi) {
        System.arraycopy(a, lo, aux, lo, hi - lo + 1);
        int i = lo, j = mid + 1;
        for (int k = lo; k <= hi; k++) {
            if (i > mid) {
                a[k] = aux[j++];
            } else if (j > hi) {
                a[k] = aux[i++];
            } else {
                comparisons++;
                if (aux[j] < aux[i]) a[k] = aux[j++];
                else a[k] = aux[i++];
            }
            swaps++;
        }
    }
}
