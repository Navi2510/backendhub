class Solution {
public:
    int minDifference(vector<int>& arr) {
        int n = (int)arr.size(), total = 0;
        for (int x : arr) total += x;
        vector<vector<int>> dp(n, vector<int>(total + 1, -1));   // ek hi dp saare s1 ke liye share

        // Step 1: har s1 check, memo se fast
        int mini = INT_MAX;
        for (int s1 = 0; s1 <= total; s1++) {
            if (f(n - 1, s1, arr, dp)) mini = min(mini, abs(total - 2 * s1));
        }
        return mini;
    }

    bool f(int i, int target, vector<int>& arr, vector<vector<int>>& dp) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        if (dp[i][target] != -1) return dp[i][target] == 1;
        bool notTake = f(i - 1, target, arr, dp);
        bool take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        dp[i][target] = (take || notTake) ? 1 : 0;
        return take || notTake;
    }
};
