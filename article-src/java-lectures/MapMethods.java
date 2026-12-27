import java.util.*;

public class MapMethods {
    public static void main(String[] args) {
        Map<Integer, String> m = new HashMap<>();
        m.put(101, "Aditya");
        m.put(102, "Rohit");
        m.put(103, "Rohan");
        System.out.println(m.size() + " " + m.containsKey(102) + " " + m.containsValue("Aditya"));
        System.out.println(m.get(101) + " " + m.get(105));

        System.out.println(m.put(104, "Abhay") + " " + m.put(103, "Abhi"));
        System.out.println(m.remove(104) + " " + m);
    }
}
