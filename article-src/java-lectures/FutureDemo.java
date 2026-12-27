import java.util.*;
import java.util.concurrent.*;

public class FutureDemo {
    public static void main(String[] args) throws Exception {
        ExecutorService executor = Executors.newFixedThreadPool(2);

        Future<Integer> f1 = executor.submit(() -> {
            Thread.sleep(200);
            return 10 + 20;
        });
        System.out.println("main goes on, finished yet? " + f1.isDone());
        System.out.println(f1.get());                       // waits here

        Future<Integer> f2 = executor.submit(() -> 10 / 0);
        try {
            f2.get();
        } catch (ExecutionException e) {
            System.out.println("caught: " + e.getCause().getMessage());
        }

        List<Callable<Integer>> tasks = List.of(() -> 10, () -> 20, () -> 30);
        int sum = 0;
        for (Future<Integer> f : executor.invokeAll(tasks)) sum += f.get();
        System.out.println(sum);
        executor.shutdown();
    }
}
