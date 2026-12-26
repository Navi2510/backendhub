import java.util.*;

class Solution {
    public int maxProfit(int[] prices, int fee) {
        int n = prices.length;
        int[] ahead = new int[2];   // dp[ind + 1]

        // Step 1: sirf agla din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            int[] cur = new int[2];
            cur[1] = Math.max(-prices[ind] + ahead[0], ahead[1]);
            cur[0] = Math.max(prices[ind] - fee + ahead[1], ahead[0]);
            ahead = cur;
        }
        return ahead[1];
    }
}
