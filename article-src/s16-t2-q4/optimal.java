import java.util.*;

class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        int[] dp = new int[n];

        // Step 1: base dp[0] = a[0]
        dp[0] = nums[0];

        // Step 2: dp[i] = max(a[i] + dp[i-2], dp[i-1])
        for (int i = 1; i < n; i++) {
            int pick = nums[i] + (i > 1 ? dp[i - 2] : 0);
            int notPick = dp[i - 1];
            dp[i] = Math.max(pick, notPick);
        }
        return dp[n - 1];
    }
}
