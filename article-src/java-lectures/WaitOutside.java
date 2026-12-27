public class WaitOutside {
    public static void main(String[] args) throws InterruptedException {
        Object lock = new Object();
        lock.notify();                       // we do not have the lock
    }
}
