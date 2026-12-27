import java.util.concurrent.*;

public class ScheduleDemo {
    public static void main(String[] args) throws InterruptedException {
        ScheduledExecutorService scheduler = Executors.newScheduledThreadPool(1);
        scheduler.schedule(() -> System.out.println("once, after 300 ms"), 300, TimeUnit.MILLISECONDS);

        CountDownLatch three = new CountDownLatch(3);
        ScheduledFuture<?> tick = scheduler.scheduleAtFixedRate(() -> {
            if (three.getCount() > 0) System.out.println("tick");
            three.countDown();
        }, 0, 80, TimeUnit.MILLISECONDS);

        three.await();
        tick.cancel(false);
        scheduler.shutdown();
    }
}
