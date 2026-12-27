import java.util.*;
import java.util.stream.*;

public class OptionalIntDemo {
    public static void main(String[] args) {
        OptionalInt max = IntStream.of(1, 2, 3, 4).filter(x -> x < 4).max();
        System.out.println(max.getAsInt());

        OptionalDouble avg = IntStream.of(1, 2, 3, 4).average();
        System.out.println(avg.getAsDouble());

        System.out.println(IntStream.empty().max().orElse(-1));
    }
}
