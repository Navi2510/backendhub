import java.util.*;

public class EnumMapDemo {
    enum Day { MONDAY, TUESDAY, WEDNESDAY }

    public static void main(String[] args) {
        Map<Day, Integer> m = new EnumMap<>(Day.class);
        m.put(Day.WEDNESDAY, 3);
        m.put(Day.MONDAY, 1);
        m.put(Day.TUESDAY, 2);
        System.out.println(m);
    }
}
