import java.util.*;

public class TreeSetDemo {
    public static void main(String[] args) {
        TreeSet<Integer> s = new TreeSet<>(List.of(80, 23, 10, 90, 50));
        System.out.println(s);
        System.out.println("first, last:   " + s.first() + " " + s.last());
        System.out.println("headSet(80):   " + s.headSet(80));
        System.out.println("tailSet(80):   " + s.tailSet(80));
        System.out.println("subSet(23,80): " + s.subSet(23, 80));
    }
}
