import java.util.*;

class Solution {
    public int frogJumpK(int[] heights, int k) {
        int n = heights.length;
        int[] dp = new int[n];

        // Step 1: base dp[0] = 0
        dp[0] = 0;

        // Step 2: dp[i] = min over j = 1..k of dp[i-j] + |h[i] - h[i-j]|
        for (int i = 1; i < n; i++) {
            int best = Integer.MAX_VALUE;
            for (int j = 1; j <= k; j++) {
                if (i - j < 0) break;
                best = Math.min(best, dp[i - j] + Math.abs(heights[i] - heights[i - j]));
            }
            dp[i] = best;
        }
        return dp[n - 1];
    }
}
