import java.util.concurrent.atomic.*;

public class AbaDemo {
    public static void main(String[] args) {
        AtomicReference<String> plain = new AtomicReference<>("A");
        String seen = plain.get();                 // T1 reads A
        plain.set("B");                            // T2 changes it ...
        plain.set("A");                            // ... and changes it back
        System.out.println("plain:   " + plain.compareAndSet(seen, "X"));

        AtomicStampedReference<String> stamped = new AtomicStampedReference<>("A", 1);
        String value = stamped.getReference();     // T1 reads A ...
        int version = stamped.getStamp();          // ... and version 1
        stamped.set("B", 2);
        stamped.set("A", 3);
        System.out.println("stamped: " + stamped.compareAndSet(value, "X", version, version + 1));
    }
}
