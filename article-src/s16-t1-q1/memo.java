import java.util.*;

class Main {
    // Memoization (top-down): pehle dp check, warna compute karke store
    static int f(int n, int[] dp) {
        if (n <= 1) return n;
        if (dp[n] != -1) return dp[n];
        return dp[n] = f(n - 1, dp) + f(n - 2, dp);
    }

    public static void main(String[] args) {
        int[] dp = new int[6];
        Arrays.fill(dp, -1);
        System.out.println("fib(5) = " + f(5, dp));
    }
}
