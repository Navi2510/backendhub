import java.util.concurrent.atomic.LongAdder;

public class AdderDemo {
    public static void main(String[] args) throws InterruptedException {
        LongAdder visits = new LongAdder();
        Thread[] t = new Thread[8];
        for (int i = 0; i < 8; i++) {
            t[i] = new Thread(() -> { for (int k = 0; k < 100_000; k++) visits.increment(); });
            t[i].start();
        }
        for (Thread x : t) x.join();
        System.out.println(visits.sum());
    }
}
