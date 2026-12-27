import java.util.concurrent.locks.*;

public class ReadWriteDemo {
    static final ReadWriteLock rw = new ReentrantReadWriteLock();
    static int value = 0;

    static void read() {
        rw.readLock().lock();
        try {
            System.out.println("reader in");
            Thread.sleep(200);
            System.out.println("reader out, value " + value);
        } catch (InterruptedException e) {
        } finally {
            rw.readLock().unlock();
        }
    }

    static void write(int newValue) {
        rw.writeLock().lock();
        try {
            value = newValue;
            System.out.println("writer wrote " + newValue);
        } finally {
            rw.writeLock().unlock();
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread r1 = new Thread(() -> read());
        Thread r2 = new Thread(() -> read());
        Thread w = new Thread(() -> write(5));
        r1.start();
        r2.start();
        Thread.sleep(50);
        w.start();
        r1.join();
        r2.join();
        w.join();
    }
}
