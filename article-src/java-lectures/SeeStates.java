public class SeeStates {
    public static void main(String[] args) throws InterruptedException {
        Object lock = new Object();
        Thread sleeper = new Thread(() -> {
            synchronized (lock) {
                try { Thread.sleep(500); } catch (InterruptedException e) { }
            }
        });
        Thread blocked = new Thread(() -> { synchronized (lock) { } });
        Thread waiter = new Thread(() -> {
            try { sleeper.join(); } catch (InterruptedException e) { }
        });

        System.out.println(sleeper.getState());
        sleeper.start();
        System.out.println(sleeper.getState());
        Thread.sleep(100);
        blocked.start();
        waiter.start();
        Thread.sleep(100);

        System.out.println("sleeper: " + sleeper.getState());
        System.out.println("blocked: " + blocked.getState());
        System.out.println("waiter:  " + waiter.getState());

        waiter.join();
        System.out.println("sleeper: " + sleeper.getState());
    }
}
