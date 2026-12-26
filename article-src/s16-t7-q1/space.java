import java.util.*;

class Solution {
    public int lengthOfLIS(int[] nums) {
        int n = nums.length;
        int[] next = new int[n + 1];   // dp[ind + 1]

        // Step 1: sirf agli row chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            int[] cur = new int[n + 1];
            for (int prev = ind - 1; prev >= -1; prev--) {
                int len = next[prev + 1];
                if (prev == -1 || nums[ind] > nums[prev]) len = Math.max(len, 1 + next[ind + 1]);
                cur[prev + 1] = len;
            }
            next = cur;
        }
        return next[0];
    }
}
