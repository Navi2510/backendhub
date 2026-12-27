import java.util.*;
import java.util.stream.*;

public class SafeCollect {
    public static void main(String[] args) {
        List<Integer> result = IntStream.rangeClosed(1, 100_000).parallel()
                .boxed()
                .map(x -> x * 2)
                .toList();                       // the stream builds the list itself
        System.out.println(result.size());
        System.out.println(result.get(0) + " " + result.get(99_999));
    }
}
