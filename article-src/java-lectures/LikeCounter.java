import java.util.concurrent.atomic.AtomicInteger;

public class LikeCounter {
    private final AtomicInteger total = new AtomicInteger(0);

    void like() {
        while (true) {
            int current = total.get();                      // 1. read
            int next = current + 1;                         // 2. calculate
            if (total.compareAndSet(current, next)) {       // 3. still the same?
                return;                                     //    done
            }
            // 4. somebody was quicker: try again
        }
    }

    public static void main(String[] args) throws InterruptedException {
        LikeCounter video = new LikeCounter();
        Thread[] fans = new Thread[10];
        for (int i = 0; i < fans.length; i++) {
            fans[i] = new Thread(() -> { for (int k = 0; k < 1000; k++) video.like(); });
            fans[i].start();
        }
        for (Thread f : fans) f.join();
        System.out.println(video.total.get());
    }
}
