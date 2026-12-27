import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class OrderPool {
    public static void main(String[] args) throws Exception {
        AtomicInteger number = new AtomicInteger();
        ThreadFactory names = task -> new Thread(task, "order-worker-" + number.incrementAndGet());

        ThreadPoolExecutor pool = new ThreadPoolExecutor(
                2, 4, 30, TimeUnit.SECONDS,
                new ArrayBlockingQueue<>(100),
                names,
                new ThreadPoolExecutor.CallerRunsPolicy());

        Future<String> f = pool.submit(() -> "order done by " + Thread.currentThread().getName());
        System.out.println(f.get());
        System.out.println("threads now: " + pool.getPoolSize());

        pool.prestartAllCoreThreads();
        System.out.println("after prestart: " + pool.getPoolSize());
        pool.shutdown();
        pool.awaitTermination(5, TimeUnit.SECONDS);
        System.out.println("completed: " + pool.getCompletedTaskCount());
    }
}
