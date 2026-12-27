import java.util.*;

public class StackWithDeque {
    public static void main(String[] args) {
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1);
        stack.push(2);
        stack.push(3);
        System.out.println(stack.peek() + " " + stack);
        System.out.println(stack.pop() + " " + stack.pop() + " " + stack.pop());
    }
}
