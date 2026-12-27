import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.RecursiveAction;
import java.util.concurrent.atomic.AtomicInteger;

public class PrintParts extends RecursiveAction {
    static final int THRESHOLD = 3;
    static final AtomicInteger done = new AtomicInteger();
    final int[] a; final int from, to;

    PrintParts(int[] a, int from, int to) { this.a = a; this.from = from; this.to = to; }

    @Override protected void compute() {               // void: nothing is returned
        if (to - from <= THRESHOLD) {
            for (int i = from; i < to; i++) { a[i] *= 2; done.incrementAndGet(); }
            return;
        }
        int mid = (from + to) / 2;
        invokeAll(new PrintParts(a, from, mid), new PrintParts(a, mid, to));
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4, 5, 6, 7, 8};
        ForkJoinPool.commonPool().invoke(new PrintParts(a, 0, a.length));
        System.out.println(java.util.Arrays.toString(a) + ", " + done.get() + " done");
    }
}
