import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.*;

public class TryLockDemo {
    public static void main(String[] args) throws InterruptedException {
        ReentrantLock lock = new ReentrantLock();
        Thread t1 = new Thread(() -> {
            if (lock.tryLock()) {
                try { System.out.println("t1: got it"); } finally { lock.unlock(); }
            } else {
                System.out.println("t1: not free, I do something else");
            }
            try {
                if (lock.tryLock(2, TimeUnit.SECONDS)) {
                    try { System.out.println("t1: got it after waiting"); } finally { lock.unlock(); }
                }
            } catch (InterruptedException e) { }
        });

        lock.lock();
        try {
            lock.lock();                       // the same thread may do it again
            System.out.println("main holds it " + lock.getHoldCount() + " times");
            lock.unlock();
            t1.start();
            Thread.sleep(200);
        } finally {
            lock.unlock();
        }
        t1.join();
    }
}
