public class StartOrRun {
    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> System.out.println("I run in " + Thread.currentThread().getName());

        Thread a = new Thread(task, "worker-a");
        a.run();                         // a normal method call

        Thread b = new Thread(task, "worker-b");
        b.start();                       // a new thread
        b.join();

        b.start();                       // a second time
    }
}
