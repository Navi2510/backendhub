import java.util.*;

class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        if (n == 1) return nums[0];
        int[] dp1 = new int[n], dp2 = new int[n];
        Arrays.fill(dp1, -1);
        Arrays.fill(dp2, -1);

        // Step 1: dono ranges ka memo alag
        return Math.max(f(n - 2, 0, nums, dp1), f(n - 1, 1, nums, dp2));
    }

    private int f(int i, int lo, int[] a, int[] dp) {
        if (i == lo) return a[lo];
        if (i < lo) return 0;
        if (dp[i] != -1) return dp[i];
        int pick = a[i] + f(i - 2, lo, a, dp);
        int notPick = f(i - 1, lo, a, dp);
        return dp[i] = Math.max(pick, notPick);
    }
}
