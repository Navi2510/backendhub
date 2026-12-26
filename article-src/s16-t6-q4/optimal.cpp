class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n = (int)prices.size();
        vector<vector<vector<int>>> dp(n + 1, vector<vector<int>>(2, vector<int>(k + 1, 0)));   // ind = n ya cap = 0 → 0 (base)

        // Step 1: ind peeche se, cap = 1..K
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int cap = 1; cap <= k; cap++) {
                dp[ind][1][cap] = max(-prices[ind] + dp[ind + 1][0][cap], dp[ind + 1][1][cap]);
                dp[ind][0][cap] = max(prices[ind] + dp[ind + 1][1][cap - 1], dp[ind + 1][0][cap]);
            }
        }
        return dp[0][1][k];
    }
};
