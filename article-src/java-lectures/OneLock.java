public class OneLock {
    static class Test {
        synchronized void m1() { work("m1"); }
        synchronized void m2() { work("m2"); }

        void work(String name) {
            System.out.println(name + " entered");
            try { Thread.sleep(200); } catch (InterruptedException e) { }
            System.out.println(name + " left");
        }
    }

    static void run(Test a, Test b) throws InterruptedException {
        Thread t1 = new Thread(() -> a.m1());
        Thread t2 = new Thread(() -> b.m2());
        t1.start();
        Thread.sleep(50);                 // T1 shall be the first
        t2.start();
        t1.join();
        t2.join();
    }

    public static void main(String[] args) throws InterruptedException {
        Test test = new Test();
        System.out.println("-- the same object");
        run(test, test);
        System.out.println("-- two objects");
        run(new Test(), new Test());
    }
}
