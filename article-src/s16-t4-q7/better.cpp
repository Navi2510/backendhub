class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        int n = (int)coins.size();
        vector<vector<int>> dp(n, vector<int>(amount + 1, -1));
        int ans = f(n - 1, amount, coins, dp);
        return (ans >= 1000000000) ? -1 : ans;
    }

    int f(int i, int T, vector<int>& coins, vector<vector<int>>& dp) {
        if (i == 0) return (T % coins[0] == 0) ? T / coins[0] : 1000000000;

        if (dp[i][T] != -1) return dp[i][T];   // Step 1: pehle se pata

        // Step 2: not take / take (same i)
        int notTake = f(i - 1, T, coins, dp);
        int take = 1000000000;
        if (coins[i] <= T) take = 1 + f(i, T - coins[i], coins, dp);
        return dp[i][T] = min(take, notTake);
    }
};
