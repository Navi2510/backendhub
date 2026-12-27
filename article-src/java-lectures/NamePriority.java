public class NamePriority {
    public static void main(String[] args) throws InterruptedException {
        Thread t = new Thread(() -> System.out.println("I am " + Thread.currentThread().getName()));
        System.out.println(t.getPriority());
        t.setPriority(Thread.MAX_PRIORITY);
        System.out.println(t.getPriority());
        t.setName("worker-1");
        t.start();
        t.join();
    }
}
