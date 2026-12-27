import java.util.*;

public class NullKeys {
    public static void main(String[] args) {
        Map<Integer, String> m = new HashMap<>();
        m.put(null, "first");
        m.put(null, "second");               // the same key again
        m.put(1, null);
        m.put(2, null);
        System.out.println(m);

        Set<String> t = new TreeSet<>();
        t.add(null);
    }
}
