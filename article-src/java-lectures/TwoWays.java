public class TwoWays {
    static class MyThread extends Thread {
        @Override public void run() { System.out.println("extends Thread"); }
    }

    static class MyTask implements Runnable {
        @Override public void run() { System.out.println("implements Runnable"); }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread t1 = new MyThread();
        t1.start();
        t1.join();                       // wait, so that the order is fixed

        Thread t2 = new Thread(new MyTask());
        t2.start();
        t2.join();

        Thread t3 = new Thread(() -> System.out.println("lambda"));
        t3.start();
        t3.join();
    }
}
