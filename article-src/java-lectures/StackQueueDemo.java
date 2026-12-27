import java.util.*;

public class StackQueueDemo {
    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();
        Queue<Integer> queue = new ArrayDeque<>();
        for (int x = 2; x <= 4; x++) {
            stack.push(x);
            queue.add(x);
        }
        System.out.println("stack: " + stack.pop() + " " + stack.pop() + " " + stack.pop());
        System.out.println("queue: " + queue.remove() + " " + queue.remove() + " " + queue.remove());

        System.out.println(new TreeSet<>(List.of(10, 5, 16, 12)));
    }
}
