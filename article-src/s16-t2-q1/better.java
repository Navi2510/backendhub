import java.util.*;

class Solution {
    public int climbStairs(int n) {
        int[] dp = new int[n + 1];
        Arrays.fill(dp, -1);
        return f(n, dp);
    }

    private int f(int n, int[] dp) {
        if (n <= 1) return 1;

        // Step 1: pehle se nikala hai → wahi do
        if (dp[n] != -1) return dp[n];

        // Step 2: nikaalo aur store karo
        return dp[n] = f(n - 1, dp) + f(n - 2, dp);
    }
}
