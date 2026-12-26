class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        return f(0, 1, prices, fee);
    }

    // f(ind, buy) = din ind se aage max profit; buy = 1 → kharid sakte, 0 → pehle bechna hai
    int f(int ind, int buy, vector<int>& prices, int fee) {
        // Step 1: din khatam → 0
        if (ind == (int)prices.size()) return 0;

        // Step 2: buy allowed → kharido ya chhodo
        if (buy == 1) {
            return max(-prices[ind] + f(ind + 1, 0, prices, fee), f(ind + 1, 1, prices, fee));
        }

        // Step 3: stock haath me → becho ya rakho
        return max(prices[ind] - fee + f(ind + 1, 1, prices, fee), f(ind + 1, 0, prices, fee));
    }
};
