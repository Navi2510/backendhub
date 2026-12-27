import java.util.*;

public class IdentityMapDemo {
    public static void main(String[] args) {
        String a = new String("Aditya");
        String b = new String("Aditya");
        System.out.println(a.equals(b) + " " + (a == b));

        Map<String, Integer> normal = new HashMap<>();
        normal.put(a, 1);
        normal.put(b, 2);
        Map<String, Integer> identity = new IdentityHashMap<>();
        identity.put(a, 1);
        identity.put(b, 2);
        System.out.println(normal.size() + " " + identity.size());
    }
}
