import java.util.*;

class Solution {
    public int rob(int[] nums) {
        // Step 1: prev = dp[i-1], prev2 = dp[i-2]
        int prev = nums[0], prev2 = 0;

        for (int i = 1; i < nums.length; i++) {
            int pick = nums[i] + prev2;
            int notPick = prev;
            int cur = Math.max(pick, notPick);

            // Step 2: aage khiskao
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
}
