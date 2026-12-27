import java.util.concurrent.locks.StampedLock;

public class PointDemo {
    private final StampedLock lock = new StampedLock();
    private double x, y;

    void move(double newX, double newY) {
        long stamp = lock.writeLock();
        try { x = newX; y = newY; }
        finally { lock.unlockWrite(stamp); }
    }

    double distanceFromOrigin() {
        long stamp = lock.tryOptimisticRead();
        double cx = x, cy = y;                         // copy BOTH fields first
        if (!lock.validate(stamp)) {                   // somebody wrote in between
            stamp = lock.readLock();
            try { cx = x; cy = y; }
            finally { lock.unlockRead(stamp); }
        }
        return Math.sqrt(cx * cx + cy * cy);           // work only with the copies
    }

    public static void main(String[] args) {
        PointDemo p = new PointDemo();
        p.move(3, 4);
        System.out.println(p.distanceFromOrigin());
    }
}
