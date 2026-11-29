public class BubbleSort extends AbstractSort {
    public String getName() { return "Bubble Sort"; }
    public String getComplexity() { return "O(n^2)"; }

    @Override
    protected void doSort(int[] a) {
        int n = a.length;
        for (int i = 0; i < n - 1; i++) {
            boolean trocou = false;
            for (int j = 0; j < n - 1 - i; j++) {
                comparisons++;
                if (a[j] > a[j + 1]) {
                    int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                    swaps++;
                    trocou = true;
                }
            }
            if (!trocou) break; // versao com parada antecipada
        }
    }
}
