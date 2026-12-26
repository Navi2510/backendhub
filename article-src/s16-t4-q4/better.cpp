class Solution {
public:
    static const int MOD = 1000000007;

    int perfectSum(vector<int>& arr, int target) {
        int n = (int)arr.size();
        vector<vector<int>> dp(n, vector<int>(target + 1, -1));
        return f(n - 1, target, arr, dp);
    }

    int f(int i, int target, vector<int>& arr, vector<vector<int>>& dp) {
        if (i == 0) {
            if (target == 0 && arr[0] == 0) return 2;
            if (target == 0 || target == arr[0]) return 1;
            return 0;
        }

        if (dp[i][target] != -1) return dp[i][target];   // Step 1: pehle se pata

        // Step 2: not pick + pick, phir store
        int notTake = f(i - 1, target, arr, dp);
        int take = 0;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        return dp[i][target] = (notTake + take) % MOD;
    }
};
