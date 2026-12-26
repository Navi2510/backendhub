import java.util.*;

class Solution {
    public int findTargetSumWays(int[] nums, int target) {
        // Step 1: S1 - S2 = target, S1 + S2 = total → S2 = (total - target) / 2
        int total = 0;
        for (int x : nums) total += x;
        if (total - target < 0 || (total - target) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int s2 = (total - target) / 2;

        // Step 2: memo count
        int[][] dp = new int[nums.length][s2 + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(nums.length - 1, s2, nums, dp);
    }

    private int f(int i, int target, int[] nums, int[][] dp) {
        if (i == 0) {
            if (target == 0 && nums[0] == 0) return 2;
            if (target == 0 || target == nums[0]) return 1;
            return 0;
        }

        if (dp[i][target] != -1) return dp[i][target];   // Step 1: pehle se pata

        // Step 2: not pick + pick, phir store
        int notTake = f(i - 1, target, nums, dp);
        int take = 0;
        if (nums[i] <= target) take = f(i - 1, target - nums[i], nums, dp);
        return dp[i][target] = notTake + take;
    }
}
