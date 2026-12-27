import java.util.*;
import java.util.stream.*;

public class StreamTwice {
    public static void main(String[] args) {
        Stream<Integer> s = List.of(1, 2, 3).stream();
        s.forEach(System.out::println);
        s.forEach(System.out::println);              // the same stream again
    }
}
