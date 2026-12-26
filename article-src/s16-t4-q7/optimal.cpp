class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        int n = (int)coins.size();
        vector<vector<int>> dp(n, vector<int>(amount + 1, 0));

        // Step 1: base row → sirf coin 0
        for (int T = 0; T <= amount; T++) dp[0][T] = (T % coins[0] == 0) ? T / coins[0] : 1000000000;

        // Step 2: row by row; take same row se (unlimited)
        for (int i = 1; i < n; i++) {
            for (int T = 0; T <= amount; T++) {
                int notTake = dp[i - 1][T];
                int take = 1000000000;
                if (coins[i] <= T) take = 1 + dp[i][T - coins[i]];
                dp[i][T] = min(take, notTake);
            }
        }
        int ans = dp[n - 1][amount];
        return (ans >= 1000000000) ? -1 : ans;
    }
};
