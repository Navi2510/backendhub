import java.util.concurrent.*;

public class PoolDemo {
    static BlockingQueue<String> pool = new ArrayBlockingQueue<>(2);

    static String borrow() throws InterruptedException {
        String c = pool.poll(100, TimeUnit.MILLISECONDS);          // wait, but not for ever
        if (c == null) throw new IllegalStateException("no connection, timeout");
        return c;
    }

    public static void main(String[] args) throws Exception {
        pool.add("connection 1");                                  // opened once, at the start
        pool.add("connection 2");

        String a = borrow(), b = borrow();
        System.out.println("A has " + a + ", B has " + b);
        try { borrow(); } catch (IllegalStateException e) { System.out.println("C: " + e.getMessage()); }

        pool.add(a);                                               // "close": only given back
        System.out.println("C has " + borrow());
    }
}
