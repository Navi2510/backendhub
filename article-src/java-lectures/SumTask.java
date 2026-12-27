import java.util.concurrent.*;

public class SumTask extends RecursiveTask<Integer> {
    private final int[] arr;
    private final int start, end;                 // end is not included

    SumTask(int[] arr, int start, int end) {
        this.arr = arr;
        this.start = start;
        this.end = end;
    }

    @Override protected Integer compute() {
        if (end - start <= 2) {                   // small enough: do it directly
            int sum = 0;
            for (int i = start; i < end; i++) sum += arr[i];
            return sum;
        }
        int mid = (start + end) / 2;
        SumTask left = new SumTask(arr, start, mid);
        SumTask right = new SumTask(arr, mid, end);
        left.fork();                              // somebody else may take this
        int rightSum = right.compute();           // I do this myself
        return left.join() + rightSum;            // wait for the left half
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5, 6, 7, 8};
        ForkJoinPool pool = new ForkJoinPool();
        System.out.println(pool.invoke(new SumTask(arr, 0, arr.length)));
        pool.shutdown();
    }
}
