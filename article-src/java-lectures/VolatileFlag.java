public class VolatileFlag {
    static volatile boolean flag = false;

    public static void main(String[] args) throws InterruptedException {
        Thread t2 = new Thread(() -> {
            while (!flag) {
                // wait
            }
            System.out.println("t2 has seen the change");
        });
        t2.start();

        Thread.sleep(200);
        flag = true;
        t2.join();
        System.out.println("finished");
    }
}
