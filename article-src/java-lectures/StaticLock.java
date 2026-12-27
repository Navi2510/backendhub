public class StaticLock {
    static synchronized void a() { work("static a"); }      // lock: StaticLock.class
    synchronized void b() { work("instance b"); }           // lock: this

    static void work(String name) {
        System.out.println(name + " entered");
        try { Thread.sleep(200); } catch (InterruptedException e) { }
        System.out.println(name + " left");
    }

    public static void main(String[] args) throws InterruptedException {
        StaticLock obj = new StaticLock();
        Thread t1 = new Thread(StaticLock::a);
        Thread t2 = new Thread(obj::b);
        t1.start();
        Thread.sleep(50);
        t2.start();
    }
}
