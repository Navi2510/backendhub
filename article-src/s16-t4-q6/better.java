import java.util.*;

class Solution {
    public int knapsack(int W, int[] val, int[] wt) {
        int n = val.length;
        int[][] dp = new int[n][W + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(n - 1, W, val, wt, dp);
    }

    private int f(int i, int cap, int[] val, int[] wt, int[][] dp) {
        if (i == 0) return (wt[0] <= cap) ? val[0] : 0;

        if (dp[i][cap] != -1) return dp[i][cap];   // Step 1: pehle se pata

        // Step 2: not take / take, store
        int notTake = f(i - 1, cap, val, wt, dp);
        int take = Integer.MIN_VALUE;
        if (wt[i] <= cap) take = val[i] + f(i - 1, cap - wt[i], val, wt, dp);
        return dp[i][cap] = Math.max(take, notTake);
    }
}
