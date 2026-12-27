import java.util.*;

public class MapSafeMethods {
    public static void main(String[] args) {
        Map<Integer, String> m = new TreeMap<>(Map.of(101, "Aditya", 102, "Rohit", 103, "Rohan"));

        System.out.println(m.getOrDefault(102, "Unknown") + " " + m.getOrDefault(105, "Unknown"));

        m.putIfAbsent(103, "Abhi");              // 103 is there: nothing happens
        m.putIfAbsent(104, "Abhi");              // new
        System.out.println(m);

        System.out.println(m.remove(101, "Abhi") + " " + m.replace(101, "Rohit", "Sonu"));
        m.replace(101, "Sonu");
        m.replace(200, "Nobody");                // no such key: nothing happens
        System.out.println(m);
    }
}
