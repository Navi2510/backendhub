import java.util.*;

class Solution {
    public int maxProfit(int k, int[] prices) {
        return f(0, 1, k, prices);
    }

    // f(ind, buy, cap) = din ind se max profit, cap = bache hue transactions
    private int f(int ind, int buy, int cap, int[] prices) {
        // Step 1: din khatam ya transactions khatam → 0
        if (ind == prices.length || cap == 0) return 0;

        // Step 2: buy → kharido ya chhodo
        if (buy == 1) return Math.max(-prices[ind] + f(ind + 1, 0, cap, prices), f(ind + 1, 1, cap, prices));

        // Step 3: sell → transaction poora, cap - 1
        return Math.max(prices[ind] + f(ind + 1, 1, cap - 1, prices), f(ind + 1, 0, cap, prices));
    }
}
