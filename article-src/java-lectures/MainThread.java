public class MainThread {
    public static void main(String[] args) throws InterruptedException {
        System.out.println(Thread.currentThread().getName());

        Thread t1 = new Thread(() -> System.out.println(Thread.currentThread().getName()), "T1");
        t1.start();
        t1.join();                    // wait until T1 is done
        System.out.println("back in " + Thread.currentThread().getName());
    }
}
