import java.util.concurrent.*;

public class FutureStates {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newSingleThreadExecutor();

        Future<Integer> bad = pool.submit(() -> 10 / 0);
        try { bad.get(); }
        catch (ExecutionException e) { System.out.println("reason: " + e.getCause().getMessage()); }
        System.out.println("isDone: " + bad.isDone());          // true, although it failed

        Future<String> slow = pool.submit(() -> { Thread.sleep(5000); return "late"; });
        slow.cancel(true);
        System.out.println("isCancelled: " + slow.isCancelled() + ", isDone: " + slow.isDone());
        try { slow.get(); }
        catch (CancellationException e) { System.out.println("CancellationException"); }
        pool.shutdown();
    }
}
