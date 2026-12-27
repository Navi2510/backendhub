import java.util.*;

public class SharedHeap {
    static List<String> shared = Collections.synchronizedList(new ArrayList<>());   // on the heap

    static void work(String text) {
        int local = text.length();          // on the stack of the thread that runs this
        shared.add(text + local);
    }

    public static void main(String[] args) throws InterruptedException {
        Thread t1 = new Thread(() -> work("one"));
        t1.start();
        t1.join();
        work("three");
        System.out.println(shared);
    }
}
