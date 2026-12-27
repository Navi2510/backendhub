public class DaemonDemo {
    public static void main(String[] args) throws InterruptedException {
        Thread d = new Thread(() -> {
            while (true) {                       // would run for ever
                try { Thread.sleep(10); } catch (InterruptedException e) { }
            }
        });
        d.setDaemon(true);                       // before start()
        d.start();
        Thread.sleep(50);
        System.out.println("main ends, daemon alive: " + d.isAlive());
    }
}
