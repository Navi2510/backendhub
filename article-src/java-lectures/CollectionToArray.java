import java.util.*;

public class CollectionToArray {
    public static void main(String[] args) {
        Collection<Integer> c = new LinkedList<>(List.of(1, 2, 3));

        Object[] a = c.toArray();                    // array of Object
        System.out.println(a.length);

        Integer[] b = c.toArray(new Integer[0]);     // array of Integer
        for (Integer i : b) System.out.println(i * 10);
    }
}
