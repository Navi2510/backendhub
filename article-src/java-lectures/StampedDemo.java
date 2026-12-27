import java.util.concurrent.locks.StampedLock;

public class StampedDemo {
    static final StampedLock lock = new StampedLock();
    static int value = 1;

    static void write(int v) {
        long stamp = lock.writeLock();
        try { value = v; } finally { lock.unlockWrite(stamp); }
    }

    static int read(boolean disturb) {
        long stamp = lock.tryOptimisticRead();        // no lock at all
        int current = value;
        if (disturb) write(value + 1);                // somebody writes in between
        if (lock.validate(stamp)) {
            System.out.println("nobody has written");
            return current;
        }
        System.out.println("changed, so I read again with a real lock");
        stamp = lock.readLock();
        try { return value; } finally { lock.unlockRead(stamp); }
    }

    public static void main(String[] args) {
        System.out.println(read(false));
        System.out.println(read(true));
    }
}
