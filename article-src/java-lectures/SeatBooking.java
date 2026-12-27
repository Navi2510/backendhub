import java.util.concurrent.atomic.*;

public class SeatBooking {
    private final AtomicReference<String> seat = new AtomicReference<>("EMPTY");

    boolean book(String name) {
        return seat.compareAndSet("EMPTY", name);
    }

    public static void main(String[] args) throws InterruptedException {
        SeatBooking cinema = new SeatBooking();
        AtomicInteger successes = new AtomicInteger();
        Thread[] people = new Thread[100];
        for (int i = 0; i < people.length; i++) {
            String name = "person-" + i;
            people[i] = new Thread(() -> { if (cinema.book(name)) successes.incrementAndGet(); });
            people[i].start();
        }
        for (Thread p : people) p.join();
        System.out.println("100 wanted the seat, " + successes.get() + " got it");
    }
}
