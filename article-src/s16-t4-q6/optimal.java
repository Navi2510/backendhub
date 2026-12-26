import java.util.*;

class Solution {
    public int knapsack(int W, int[] val, int[] wt) {
        int n = val.length;
        int[][] dp = new int[n][W + 1];

        // Step 1: base row → jahan wt[0] fit ho, val[0]
        for (int cap = wt[0]; cap <= W; cap++) dp[0][cap] = val[0];

        // Step 2: row by row
        for (int i = 1; i < n; i++) {
            for (int cap = 0; cap <= W; cap++) {
                int notTake = dp[i - 1][cap];
                int take = Integer.MIN_VALUE;
                if (wt[i] <= cap) take = val[i] + dp[i - 1][cap - wt[i]];
                dp[i][cap] = Math.max(take, notTake);
            }
        }
        return dp[n - 1][W];
    }
}
