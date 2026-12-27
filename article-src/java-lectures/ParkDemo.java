import java.util.concurrent.locks.LockSupport;

public class ParkDemo {
    public static void main(String[] args) throws InterruptedException {
        Thread t = new Thread(() -> { LockSupport.park(); System.out.println("woken up"); });
        t.start();
        while (t.getState() != Thread.State.WAITING) Thread.sleep(5);
        System.out.println(t.getState());
        LockSupport.unpark(t);                         // wakes exactly this thread
        t.join();
    }
}
