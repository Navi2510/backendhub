public class ProducerConsumer {
    static class Box {
        private int item;
        private boolean full = false;

        synchronized void produce(int value) throws InterruptedException {
            while (full) wait();             // wait until there is room
            item = value;
            full = true;
            System.out.println("produced " + value);
            notifyAll();
        }

        synchronized void consume() throws InterruptedException {
            while (!full) wait();            // wait until something is there
            System.out.println("consumed " + item);
            full = false;
            notifyAll();
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Box box = new Box();
        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 3; i++) box.produce(i);
            } catch (InterruptedException e) { }
        });
        Thread consumer = new Thread(() -> {
            try {
                for (int i = 1; i <= 3; i++) box.consume();
            } catch (InterruptedException e) { }
        });
        consumer.start();                    // the consumer comes first on purpose
        producer.start();
        consumer.join();
        producer.join();
    }
}
