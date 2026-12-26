class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n = (int)prices.size();
        vector<vector<int>> dp(n + 1, vector<int>(2, 0));   // dp[n][*] = 0 (base) already

        // Step 1: aakhri din se peeche bharo
        for (int ind = n - 1; ind >= 0; ind--) {
            // buy = 1
            dp[ind][1] = max(-prices[ind] + dp[ind + 1][0], dp[ind + 1][1]);
            // buy = 0
            dp[ind][0] = max(prices[ind] - fee + dp[ind + 1][1], dp[ind + 1][0]);
        }
        return dp[0][1];
    }
};
