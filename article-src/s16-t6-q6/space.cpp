class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n = (int)prices.size();
        vector<int> ahead(2, 0);   // dp[ind + 1]

        // Step 1: sirf agla din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            vector<int> cur(2, 0);
            cur[1] = max(-prices[ind] + ahead[0], ahead[1]);
            cur[0] = max(prices[ind] - fee + ahead[1], ahead[0]);
            ahead = cur;
        }
        return ahead[1];
    }
};
