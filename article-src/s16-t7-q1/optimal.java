import java.util.*;

class Solution {
    public int lengthOfLIS(int[] nums) {
        int n = nums.length;
        int[][] dp = new int[n + 1][n + 1];   // dp[n][*] = 0 (base)

        // Step 1: ind peeche se, prev = ind-1 .. -1
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int prev = ind - 1; prev >= -1; prev--) {
                int len = dp[ind + 1][prev + 1];                                                           // not take
                if (prev == -1 || nums[ind] > nums[prev]) len = Math.max(len, 1 + dp[ind + 1][ind + 1]);   // take
                dp[ind][prev + 1] = len;
            }
        }
        return dp[0][0];   // ind = 0, prev = -1
    }
}
