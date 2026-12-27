import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;

public class AtomicFunctions {
    record User(String name) {}

    public static void main(String[] args) {
        AtomicInteger n = new AtomicInteger(10);
        System.out.println(n.getAndUpdate(x -> x * 2) + " then " + n.get());
        System.out.println(n.accumulateAndGet(5, Integer::sum));
        System.out.println(n.getAndSet(1) + " then " + n.get());

        AtomicReference<User> ref = new AtomicReference<>(new User("Aditya"));
        User same = new User("Aditya");
        System.out.println(same.equals(ref.get()));                         // equal
        System.out.println(ref.compareAndSet(same, new User("Rohit")));     // another object!
        User exact = ref.get();
        System.out.println(ref.compareAndSet(exact, new User("Rohit")));
    }
}
