class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n = (int)prices.size();
        vector<vector<int>> after(2, vector<int>(k + 1, 0));   // dp[ind + 1]

        // Step 1: sirf agla din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            vector<vector<int>> cur(2, vector<int>(k + 1, 0));
            for (int cap = 1; cap <= k; cap++) {
                cur[1][cap] = max(-prices[ind] + after[0][cap], after[1][cap]);
                cur[0][cap] = max(prices[ind] + after[1][cap - 1], after[0][cap]);
            }
            after = cur;
        }
        return after[1][k];
    }
};
