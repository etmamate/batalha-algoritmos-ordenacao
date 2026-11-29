public class InsertionSort extends AbstractSort {
    public String getName() { return "Insertion Sort"; }
    public String getComplexity() { return "O(n^2)"; }

    /** "swaps" = movimentos (deslocamentos + insercao da chave). */
    @Override
    protected void doSort(int[] a) {
        for (int i = 1; i < a.length; i++) {
            int chave = a[i];
            int j = i - 1;
            while (j >= 0) {
                comparisons++;
                if (a[j] > chave) { a[j + 1] = a[j]; swaps++; j--; }
                else break;
            }
            if (j + 1 != i) { a[j + 1] = chave; swaps++; }
        }
    }
}
