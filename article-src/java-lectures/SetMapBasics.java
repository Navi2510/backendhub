import java.util.*;

public class SetMapBasics {
    public static void main(String[] args) {
        Set<String> s = new HashSet<>();
        s.add("Aditya");
        s.add("Rohit");
        s.add("Rohan");
        System.out.println(s.contains("Aditya") + " " + s.contains("Abhay"));

        Map<Integer, String> m = new HashMap<>();
        m.put(101, "Aditya");
        m.put(102, "Rohit");
        m.put(103, "Aditya");                // a value may repeat
        System.out.println(m.containsKey(101) + " " + m.get(102));
    }
}
