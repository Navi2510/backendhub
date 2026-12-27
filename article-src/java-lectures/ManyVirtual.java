import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class ManyVirtual {
    public static void main(String[] args) throws InterruptedException {
        Thread v = Thread.startVirtualThread(
                () -> System.out.println("virtual? " + Thread.currentThread().isVirtual()));
        v.join();

        AtomicInteger done = new AtomicInteger();
        try (ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 10_000; i++) {
                executor.submit(() -> {
                    Thread.sleep(100);            // for example, waiting for a database
                    return done.incrementAndGet();
                });
            }
        }                                         // waits here until all are finished
        System.out.println(done.get() + " tasks, each in its own thread");
    }
}
