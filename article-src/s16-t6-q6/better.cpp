class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n = (int)prices.size();
        vector<vector<int>> dp(n, vector<int>(2, -1));
        return f(0, 1, prices, dp, fee);
    }

    int f(int ind, int buy, vector<int>& prices, vector<vector<int>>& dp, int fee) {
        if (ind == (int)prices.size()) return 0;

        if (dp[ind][buy] != -1) return dp[ind][buy];   // Step 1: pehle se pata

        // Step 2: buy / sell choices, store
        if (buy == 1) {
            return dp[ind][buy] = max(-prices[ind] + f(ind + 1, 0, prices, dp, fee), f(ind + 1, 1, prices, dp, fee));
        }
        return dp[ind][buy] = max(prices[ind] - fee + f(ind + 1, 1, prices, dp, fee), f(ind + 1, 0, prices, dp, fee));
    }
};
