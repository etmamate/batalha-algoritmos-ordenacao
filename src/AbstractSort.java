import java.lang.management.ManagementFactory;

/** Base comum: contadores, cronometro, memoria alocada e validacao. */
public abstract class AbstractSort implements SortingAlgorithm {
    protected long comparisons, swaps, time, allocBytes;

    public abstract String getName();
    public abstract String getComplexity();
    protected abstract void doSort(int[] a);

    @Override
    public final void sort(int[] a) {
        comparisons = 0;
        swaps = 0;
        com.sun.management.ThreadMXBean mx =
            (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        long tid = Thread.currentThread().getId();
        long m0 = mx.getThreadAllocatedBytes(tid);
        long t0 = System.nanoTime();
        doSort(a);
        time = System.nanoTime() - t0;
        allocBytes = mx.getThreadAllocatedBytes(tid) - m0;
    }

    @Override public long getComparisons() { return comparisons; }
    @Override public long getSwaps() { return swaps; }
    @Override public long getExecutionTime() { return time; }
    /** Memoria auxiliar alocada em heap durante sort(), em bytes. */
    public long getAllocatedBytes() { return allocBytes; }

    @Override
    public boolean isSorted(int[] a) {
        for (int i = 1; i < a.length; i++) if (a[i - 1] > a[i]) return false;
        return true;
    }
}
