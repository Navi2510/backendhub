import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length;
        int[] front2 = new int[2];   // dp[ind + 2]
        int[] front1 = new int[2];   // dp[ind + 1]

        // Step 1: sirf agle do din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            int[] cur = new int[2];
            cur[1] = Math.max(-prices[ind] + front1[0], front1[1]);
            cur[0] = Math.max(prices[ind] + front2[1], front1[0]);
            front2 = front1;
            front1 = cur;
        }
        return front1[1];
    }
}
