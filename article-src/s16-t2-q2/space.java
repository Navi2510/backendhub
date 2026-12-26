import java.util.*;

class Solution {
    public int frogJump(int[] heights) {
        int n = heights.length;

        // Step 1: prev = dp[i-1], prev2 = dp[i-2]
        int prev = 0, prev2 = 0;

        for (int i = 1; i < n; i++) {
            int one = prev + Math.abs(heights[i] - heights[i - 1]);
            int two = Integer.MAX_VALUE;
            if (i > 1) two = prev2 + Math.abs(heights[i] - heights[i - 2]);
            int cur = Math.min(one, two);

            // Step 2: aage khiskao
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
}
