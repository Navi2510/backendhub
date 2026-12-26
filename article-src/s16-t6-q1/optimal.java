import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int mini = prices[0], profit = 0;

        // Step 1: aaj bechein to sabse sasta pichhla din hi buy hona chahiye
        for (int i = 1; i < prices.length; i++) {
            int cost = prices[i] - mini;   // aaj bechne ka profit
            profit = Math.max(profit, cost);

            mini = Math.min(mini, prices[i]);   // Step 2: ab tak ka minimum update
        }
        return profit;
    }
}
