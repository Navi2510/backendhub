import java.util.*;

class Solution {
    public int maxProfit(int k, int[] prices) {
        int n = prices.length;
        int[][][] dp = new int[n][2][k + 1];
        for (int[][] a : dp)
            for (int[] b : a) Arrays.fill(b, -1);
        return f(0, 1, k, prices, dp);
    }

    private int f(int ind, int buy, int cap, int[] prices, int[][][] dp) {
        if (ind == prices.length || cap == 0) return 0;

        if (dp[ind][buy][cap] != -1) return dp[ind][buy][cap];   // Step 1: pehle se pata

        // Step 2: buy / sell, store
        if (buy == 1) return dp[ind][buy][cap] = Math.max(-prices[ind] + f(ind + 1, 0, cap, prices, dp), f(ind + 1, 1, cap, prices, dp));
        return dp[ind][buy][cap] = Math.max(prices[ind] + f(ind + 1, 1, cap - 1, prices, dp), f(ind + 1, 0, cap, prices, dp));
    }
}
