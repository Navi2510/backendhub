import java.util.*;

class Solution {
    public int maxProfit(int[] prices, int fee) {
        return f(0, 1, prices, fee);
    }

    // f(ind, buy) = din ind se aage max profit; buy = 1 → kharid sakte, 0 → pehle bechna hai
    private int f(int ind, int buy, int[] prices, int fee) {
        // Step 1: din khatam → 0
        if (ind == prices.length) return 0;

        // Step 2: buy allowed → kharido ya chhodo
        if (buy == 1) {
            return Math.max(-prices[ind] + f(ind + 1, 0, prices, fee), f(ind + 1, 1, prices, fee));
        }

        // Step 3: stock haath me → becho ya rakho
        return Math.max(prices[ind] - fee + f(ind + 1, 1, prices, fee), f(ind + 1, 0, prices, fee));
    }
}
