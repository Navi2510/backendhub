import java.util.*;

public class PriorityDemo {
    public static void main(String[] args) {
        PriorityQueue<Integer> min = new PriorityQueue<>();
        PriorityQueue<Integer> max = new PriorityQueue<>((a, b) -> b - a);
        for (int x : new int[]{10, 30, 20, 40, 50}) {
            min.offer(x);
            max.offer(x);
        }
        System.out.print("min heap: ");
        while (!min.isEmpty()) System.out.print(min.poll() + " ");
        System.out.print("\nmax heap: ");
        while (!max.isEmpty()) System.out.print(max.poll() + " ");
        System.out.println();
    }
}
