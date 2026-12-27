import java.util.*;

public class IteratorDemo {
    public static void main(String[] args) {
        show(new ArrayList<>());
        show(new LinkedList<>());
        show(new HashSet<>());
        show(new ArrayDeque<>());
    }

    static void show(Collection<Integer> c) {
        for (int x = 10; x <= 50; x += 10) c.add(x);

        Iterator<Integer> it = c.iterator();
        while (it.hasNext()) {
            System.out.print(it.next() + " ");
        }
        System.out.println(c.getClass().getSimpleName());
    }
}
