import java.util.concurrent.atomic.*;

public class AtomicMethods {
    public static void main(String[] args) {
        AtomicInteger a = new AtomicInteger(5);
        System.out.println(a.incrementAndGet() + " " + a.get());     // like ++x
        System.out.println(a.getAndIncrement() + " " + a.get());     // like x++
        System.out.println(a.addAndGet(10));
        System.out.println(a.updateAndGet(x -> x * 2));
        System.out.println(a.compareAndSet(34, 1) + " " + a.get());
        System.out.println(a.compareAndSet(34, 2) + " " + a.get());

        AtomicBoolean started = new AtomicBoolean(false);
        System.out.println(started.compareAndSet(false, true) + " " + started.compareAndSet(false, true));
    }
}
