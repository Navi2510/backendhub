import java.util.*;
import java.util.concurrent.locks.*;

public class TwoConditions {
    static class Buffer {
        private final Queue<Integer> queue = new ArrayDeque<>();
        private final ReentrantLock lock = new ReentrantLock();
        private final Condition notEmpty = lock.newCondition();
        private final Condition notFull = lock.newCondition();

        void put(int x) throws InterruptedException {
            lock.lock();
            try {
                while (queue.size() == 2) notFull.await();
                queue.add(x);
                notEmpty.signal();            // wakes only a consumer
            } finally { lock.unlock(); }
        }

        int take() throws InterruptedException {
            lock.lock();
            try {
                while (queue.isEmpty()) notEmpty.await();
                int x = queue.remove();
                notFull.signal();             // wakes only a producer
                return x;
            } finally { lock.unlock(); }
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Buffer b = new Buffer();
        Thread producer = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) b.put(i); } catch (InterruptedException e) { }
        });
        producer.start();
        int sum = 0;
        for (int i = 0; i < 5; i++) sum += b.take();
        System.out.println("everything arrived, sum = " + sum);
    }
}
