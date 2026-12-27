import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

public class LockExtras {
    public static void main(String[] args) throws Exception {
        ReentrantLock lock = new ReentrantLock();
        lock.lock();                                   // main keeps the lock

        Thread waiter = new Thread(() -> {
            try {
                lock.lockInterruptibly();              // waits, but can be called back
                try { System.out.println("got the lock"); }
                finally { lock.unlock(); }
            } catch (InterruptedException e) {
                System.out.println("waiter: I stop waiting");
            }
        });
        waiter.start();

        while (!lock.hasQueuedThreads()) TimeUnit.MILLISECONDS.sleep(5);
        System.out.println("waiting now: " + lock.getQueueLength());
        waiter.interrupt();
        waiter.join();
        System.out.println("fair? " + lock.isFair());
        lock.unlock();
    }
}
