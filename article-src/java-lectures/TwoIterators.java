import java.util.*;

public class TwoIterators {
    public static void main(String[] args) {
        List<Integer> list = List.of(10, 20, 30);
        for (int a : list) {                 // first iterator
            for (int b : list) {             // a new one each time
                System.out.print(a + "-" + b + " ");
            }
        }
        System.out.println();
    }
}
