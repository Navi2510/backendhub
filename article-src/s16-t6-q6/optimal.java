import java.util.*;

class Solution {
    public int maxProfit(int[] prices, int fee) {
        int n = prices.length;
        int[][] dp = new int[n + 1][2];   // dp[n][*] = 0 (base) already

        // Step 1: aakhri din se peeche bharo
        for (int ind = n - 1; ind >= 0; ind--) {
            // buy = 1
            dp[ind][1] = Math.max(-prices[ind] + dp[ind + 1][0], dp[ind + 1][1]);
            // buy = 0
            dp[ind][0] = Math.max(prices[ind] - fee + dp[ind + 1][1], dp[ind + 1][0]);
        }
        return dp[0][1];
    }
}
