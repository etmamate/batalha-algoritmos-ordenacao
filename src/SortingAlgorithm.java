public interface SortingAlgorithm {
    void sort(int[] array);
    long getComparisons();
    long getSwaps();
    long getExecutionTime();   // nanossegundos
    boolean isSorted(int[] array);
}
