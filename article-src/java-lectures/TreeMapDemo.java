import java.util.*;

public class TreeMapDemo {
    public static void main(String[] args) {
        TreeMap<Integer, String> m = new TreeMap<>(Map.of(101, "Aditya", 102, "Rohit", 103, "Rohan"));
        System.out.println(m.firstKey() + " " + m.lastEntry());
        System.out.println(m.headMap(103) + " " + m.tailMap(102) + " " + m.subMap(101, 103));
        System.out.println(m.lowerKey(102) + " " + m.lowerEntry(102));
        System.out.println(m.descendingMap());
    }
}
