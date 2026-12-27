import java.util.*;

public class QueueMethods {
    public static void main(String[] args) {
        Queue<Integer> q = new ArrayDeque<>();
        q.offer(1);
        q.offer(2);
        q.offer(3);
        System.out.println(q.peek() + " " + q);      // only look
        System.out.println(q.poll() + " " + q);      // take out

        q.clear();
        System.out.println(q.peek() + " " + q.poll());
        System.out.println(q.remove());
    }
}
