import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;

public class PermitDemo {
    public static void main(String[] args) throws InterruptedException {
        Semaphore permits = new Semaphore(1, true);    // 1 permit, fair
        permits.acquire();

        System.out.println(permits.tryAcquire());                             // do not wait
        System.out.println(permits.tryAcquire(200, TimeUnit.MILLISECONDS));   // wait a little
        permits.release();
        System.out.println(permits.tryAcquire());
        permits.release();
    }
}
