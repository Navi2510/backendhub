import java.util.*;

class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        int[] dp = new int[n];
        Arrays.fill(dp, -1);
        return f(n - 1, nums, dp);
    }

    private int f(int i, int[] a, int[] dp) {
        if (i == 0) return a[0];
        if (i < 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: pick / not pick, max store
        int pick = a[i] + f(i - 2, a, dp);
        int notPick = f(i - 1, a, dp);
        return dp[i] = Math.max(pick, notPick);
    }
}
