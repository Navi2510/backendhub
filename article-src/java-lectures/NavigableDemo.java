import java.util.*;

public class NavigableDemo {
    public static void main(String[] args) {
        NavigableSet<Integer> s = new TreeSet<>(List.of(80, 23, 10, 90, 50));
        System.out.println("lower(80):   " + s.lower(80));
        System.out.println("floor(80):   " + s.floor(80));
        System.out.println("ceiling(80): " + s.ceiling(80));
        System.out.println("higher(80):  " + s.higher(80));
        System.out.println("lower(10):   " + s.lower(10));

        System.out.println(s.descendingSet());
        System.out.println(s.headSet(80, true) + " " + s.subSet(23, false, 80, true));

        System.out.println(s.pollFirst() + " " + s.pollLast() + " are out, left: " + s);
    }
}
