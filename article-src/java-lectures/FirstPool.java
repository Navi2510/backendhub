import java.util.*;
import java.util.concurrent.*;

public class FirstPool {
    public static void main(String[] args) throws InterruptedException {
        ExecutorService executor = Executors.newFixedThreadPool(2);
        Set<String> names = ConcurrentHashMap.newKeySet();

        for (int i = 1; i <= 5; i++) {
            executor.execute(() -> names.add(Thread.currentThread().getName()));
        }
        executor.shutdown();
        executor.awaitTermination(5, TimeUnit.SECONDS);
        System.out.println("5 tasks, done by " + new TreeSet<>(names));
    }
}
