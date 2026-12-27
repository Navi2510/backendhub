import java.util.*;

public class CommonOnes {
    static void run(Runnable r) {
        try {
            r.run();
        } catch (RuntimeException e) {
            System.out.println(e.getClass().getSimpleName());
        }
    }

    public static void main(String[] args) {
        String none = null;
        Object text = "hello";
        run(() -> none.length());
        run(() -> System.out.println(5 / 0));
        run(() -> System.out.println(new int[]{1, 2, 3}[3]));
        run(() -> "hello".charAt(5));
        run(() -> Integer.parseInt("ab"));
        run(() -> new ArrayList<>(List.of(1)).iterator().remove());
        run(() -> System.out.println((Integer) text));
    }
}
