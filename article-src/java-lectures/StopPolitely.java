public class StopPolitely {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(() -> {
            while (!Thread.currentThread().isInterrupted()) {
                // a long task, piece by piece
            }
            System.out.println("worker: I was asked to stop, bye");
        });
        worker.start();
        Thread.sleep(100);
        worker.interrupt();
        worker.join();

        Thread sleeper = new Thread(() -> {
            try {
                Thread.sleep(10_000);
            } catch (InterruptedException e) {
                System.out.println("sleeper: woken up early, flag = "
                        + Thread.currentThread().isInterrupted());
            }
        });
        sleeper.start();
        sleeper.interrupt();
        sleeper.join();
    }
}
