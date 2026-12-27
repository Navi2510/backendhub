public class SleepJoin {
    public static void main(String[] args) throws InterruptedException {
        System.out.println("main starts");
        Thread t1 = new Thread(() -> {
            try { Thread.sleep(300); } catch (InterruptedException e) { return; }
            System.out.println("t1 is done");
        });
        t1.start();

        t1.join(100);                        // wait at most 100 ms
        System.out.println("t1 needs longer: " + t1.isAlive());

        t1.join();                           // wait until it is finished
        System.out.println("main ends, t1 alive: " + t1.isAlive());
    }
}
