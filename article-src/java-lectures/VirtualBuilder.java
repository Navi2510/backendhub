public class VirtualBuilder {
    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            Thread t = Thread.currentThread();
            System.out.println(t.getName() + ", virtual: " + t.isVirtual() + ", daemon: " + t.isDaemon());
        };
        Thread a = Thread.ofVirtual().name("order-task").start(task);
        a.join();
        Thread b = Thread.ofVirtual().name("later").unstarted(task);   // made, not started
        System.out.println(b.getState());
        b.start();
        b.join();
        Thread c = Thread.ofPlatform().name("normal").start(task);
        c.join();
    }
}
