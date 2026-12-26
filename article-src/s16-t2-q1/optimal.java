import java.util.*;

class Solution {
    public int climbStairs(int n) {
        // Step 1: dp[i] = i-th step tak pahunchne ke tareeke; base dp[0] = dp[1] = 1
        int[] dp = new int[n + 1];
        dp[0] = 1;
        if (n >= 1) dp[1] = 1;

        // Step 2: chhote se bade → dp[i] = dp[i-1] + dp[i-2]
        for (int i = 2; i <= n; i++) dp[i] = dp[i - 1] + dp[i - 2];
        return dp[n];
    }
}
