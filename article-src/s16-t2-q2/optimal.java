import java.util.*;

class Solution {
    public int frogJump(int[] heights) {
        int n = heights.length;
        int[] dp = new int[n];

        // Step 1: base dp[0] = 0
        dp[0] = 0;

        // Step 2: har stair ke liye dono pichhli stairs se aao, min lo
        for (int i = 1; i < n; i++) {
            int one = dp[i - 1] + Math.abs(heights[i] - heights[i - 1]);
            int two = Integer.MAX_VALUE;
            if (i > 1) two = dp[i - 2] + Math.abs(heights[i] - heights[i - 2]);
            dp[i] = Math.min(one, two);
        }
        return dp[n - 1];
    }
}
