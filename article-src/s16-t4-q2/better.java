import java.util.*;

class Solution {
    public boolean canPartition(int[] nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        int[][] dp = new int[nums.length][target + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(nums.length - 1, target, nums, dp);
    }

    private boolean f(int i, int target, int[] arr, int[][] dp) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        if (dp[i][target] != -1) return dp[i][target] == 1;
        boolean notTake = f(i - 1, target, arr, dp);
        boolean take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        dp[i][target] = (take || notTake) ? 1 : 0;
        return take || notTake;
    }
}
