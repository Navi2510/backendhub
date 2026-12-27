import java.util.concurrent.atomic.AtomicReferenceArray;

public class SeatArray {
    public static void main(String[] args) {
        AtomicReferenceArray<String> seats = new AtomicReferenceArray<>(5);
        System.out.println(seats.compareAndSet(2, null, "Aditya"));
        System.out.println(seats.compareAndSet(2, null, "Rohit"));
        System.out.println(seats.compareAndSet(3, null, "Rohit"));
        System.out.println(seats);
    }
}
