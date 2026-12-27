import java.util.concurrent.*;

public class PoolRules {
    public static void main(String[] args) {
        ThreadPoolExecutor pool = new ThreadPoolExecutor(
                2,                                  // corePoolSize
                4,                                  // maximumPoolSize
                10, TimeUnit.SECONDS,               // keepAliveTime for the extra ones
                new ArrayBlockingQueue<>(2));       // the queue has room for 2

        CountDownLatch gate = new CountDownLatch(1);
        Runnable longTask = () -> {
            try { gate.await(); } catch (InterruptedException e) { }
        };
        for (int i = 1; i <= 7; i++) {
            try {
                pool.execute(longTask);
                System.out.println("task " + i + ": threads " + pool.getPoolSize()
                        + ", waiting " + pool.getQueue().size());
            } catch (RejectedExecutionException e) {
                System.out.println("task " + i + ": rejected");
            }
        }
        gate.countDown();                           // now all may finish
        pool.shutdown();
    }
}
