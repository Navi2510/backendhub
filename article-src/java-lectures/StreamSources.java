import java.util.*;
import java.util.stream.*;

public class StreamSources {
    public static void main(String[] args) {
        String[] names = {"Aditya", "Rohit"};
        System.out.println(Arrays.stream(names).toList());
        System.out.println(Stream.of(1, 2, 5, 7).toList());
        System.out.println(Stream.empty().toList());

        System.out.println(Stream.iterate(1, x -> x + 1).limit(10).toList());
        System.out.println(Stream.generate(Math::random).limit(3).count());

        System.out.println(IntStream.of(1, 2, 7).sum() + " " + IntStream.rangeClosed(1, 5).boxed().toList());
        System.out.println(Stream.of(1, 2, 3).mapToInt(x -> x).max().getAsInt());
    }
}
