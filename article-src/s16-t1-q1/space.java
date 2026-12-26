import java.util.*;

class Main {
    // Space optimization: sirf pichhli do values chahiye → prev2, prev
    static int f(int n) {
        if (n <= 1) return n;
        int prev2 = 0, prev = 1;
        for (int i = 2; i <= n; i++) {
            int cur = prev + prev2;
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }

    public static void main(String[] args) {
        System.out.println("fib(5) = " + f(5));
    }
}
