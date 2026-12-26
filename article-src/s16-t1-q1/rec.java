import java.util.*;

class Main {
    // Recursion: f(n) = f(n-1) + f(n-2) → same subproblems baar-baar
    static int f(int n) {
        if (n <= 1) return n;
        return f(n - 1) + f(n - 2);
    }

    public static void main(String[] args) {
        System.out.println("fib(5) = " + f(5));
    }
}
