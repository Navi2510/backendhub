import java.util.*;

class Solution {
    public int frogJumpK(int[] heights, int k) {
        int n = heights.length;
        int[] dp = new int[n];
        Arrays.fill(dp, -1);
        return f(n - 1, heights, k, dp);
    }

    private int f(int i, int[] h, int k, int[] dp) {
        if (i == 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: k jumps try, min store
        int best = Integer.MAX_VALUE;
        for (int j = 1; j <= k; j++) {
            if (i - j < 0) break;
            best = Math.min(best, f(i - j, h, k, dp) + Math.abs(h[i] - h[i - j]));
        }
        return dp[i] = best;
    }
}
