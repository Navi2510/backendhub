class Solution {
public:
    int change(int amount, vector<int>& coins) {
        int n = (int)coins.size();
        vector<vector<long long>> dp(n, vector<long long>(amount + 1, -1));
        return (int)f(n - 1, amount, coins, dp);
    }

    long long f(int i, int T, vector<int>& coins, vector<vector<long long>>& dp) {
        if (i == 0) return (T % coins[0] == 0) ? 1 : 0;

        if (dp[i][T] != -1) return dp[i][T];   // Step 1: pehle se pata

        // Step 2: not take + take, store
        long long notTake = f(i - 1, T, coins, dp);
        long long take = 0;
        if (coins[i] <= T) take = f(i, T - coins[i], coins, dp);
        return dp[i][T] = notTake + take;
    }
};
