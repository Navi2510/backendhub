import java.util.*;

class Solution {
    public int maxProfit(int[] prices, int fee) {
        int n = prices.length;
        int[][] dp = new int[n][2];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(0, 1, prices, dp, fee);
    }

    private int f(int ind, int buy, int[] prices, int[][] dp, int fee) {
        if (ind == prices.length) return 0;

        if (dp[ind][buy] != -1) return dp[ind][buy];   // Step 1: pehle se pata

        // Step 2: buy / sell choices, store
        if (buy == 1) {
            return dp[ind][buy] = Math.max(-prices[ind] + f(ind + 1, 0, prices, dp, fee), f(ind + 1, 1, prices, dp, fee));
        }
        return dp[ind][buy] = Math.max(prices[ind] - fee + f(ind + 1, 1, prices, dp, fee), f(ind + 1, 0, prices, dp, fee));
    }
}
