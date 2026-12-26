import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length, best = 0;

        // Step 1: har buy din i, har sell din j > i
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                best = Math.max(best, prices[j] - prices[i]);
            }
        }
        return best;
    }
}
