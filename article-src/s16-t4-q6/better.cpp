class Solution {
public:
    int knapsack(int W, vector<int>& val, vector<int>& wt) {
        int n = (int)val.size();
        vector<vector<int>> dp(n, vector<int>(W + 1, -1));
        return f(n - 1, W, val, wt, dp);
    }

    int f(int i, int cap, vector<int>& val, vector<int>& wt, vector<vector<int>>& dp) {
        if (i == 0) return (wt[0] <= cap) ? val[0] : 0;

        if (dp[i][cap] != -1) return dp[i][cap];   // Step 1: pehle se pata

        // Step 2: not take / take, store
        int notTake = f(i - 1, cap, val, wt, dp);
        int take = INT_MIN;
        if (wt[i] <= cap) take = val[i] + f(i - 1, cap - wt[i], val, wt, dp);
        return dp[i][cap] = max(take, notTake);
    }
};
