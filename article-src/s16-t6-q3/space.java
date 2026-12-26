import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length;
        int[][] after = new int[2][2 + 1];   // dp[ind + 1]

        // Step 1: sirf agla din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            int[][] cur = new int[2][2 + 1];
            for (int cap = 1; cap <= 2; cap++) {
                cur[1][cap] = Math.max(-prices[ind] + after[0][cap], after[1][cap]);
                cur[0][cap] = Math.max(prices[ind] + after[1][cap - 1], after[0][cap]);
            }
            after = cur;
        }
        return after[1][2];
    }
}
