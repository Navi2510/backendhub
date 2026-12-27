import java.util.*;

public class CollectionBasics {
    public static void main(String[] args) {
        Collection<Integer> c = new ArrayList<>();
        c.add(1);
        c.add(2);
        c.add(3);

        System.out.println(c.size());
        System.out.println(c.isEmpty());
        System.out.println(c.contains(2));
        System.out.println(c);
    }
}
