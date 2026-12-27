public class OwnCopy {
    static final ThreadLocal<String> name = new ThreadLocal<>();

    static void work(String who) {
        name.set(who);
        try {
            Thread.sleep(100);                    // the other one sets its name meanwhile
            System.out.println(who + " finds " + name.get());
        } catch (InterruptedException e) {
        } finally {
            name.remove();                        // important in thread pools
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread t1 = new Thread(() -> work("Aditya"));
        t1.start();
        Thread.sleep(50);
        Thread t2 = new Thread(() -> work("Rohit"));
        t2.start();
        t1.join();
        t2.join();
        System.out.println("main finds " + name.get());
    }
}
