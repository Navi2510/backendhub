import java.util.*;

public class BulkMethods {
    public static void main(String[] args) {
        Collection<Integer> c = new ArrayList<>(List.of(1, 2, 3));

        c.addAll(List.of(5, 6, 7));
        System.out.println("addAll:      " + c);
        System.out.println("containsAll: " + c.containsAll(List.of(1, 2, 3)));

        c.removeAll(List.of(1, 2));
        System.out.println("removeAll:   " + c);

        c.retainAll(List.of(3, 5));
        System.out.println("retainAll:   " + c);

        c.clear();
        System.out.println("clear:       " + c + " " + c.isEmpty());
    }
}
