import java.util.*;

public class MapViews {
    public static void main(String[] args) {
        Map<Integer, String> m = new HashMap<>();
        m.put(101, "Aditya");
        m.put(102, "Rohit");
        m.put(103, "Rohan");

        Set<Integer> keys = m.keySet();
        Collection<String> values = m.values();
        System.out.println(keys + " " + values);

        for (Map.Entry<Integer, String> e : m.entrySet()) {
            System.out.println(e.getKey() + " -> " + e.getValue());
        }
    }
}
