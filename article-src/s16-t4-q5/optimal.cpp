class Solution {
public:
    static const int MOD = 1000000007;

    int countPartitions(vector<int>& arr, int d) {
        // Step 1: S1 - S2 = d, S1 + S2 = total → S2 = (total - d) / 2
        int total = 0;
        for (int x : arr) total += x;
        if (total - d < 0 || (total - d) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int target = (total - d) / 2;

        // Step 2: count table
        int n = (int)arr.size();
        vector<vector<int>> dp(n, vector<int>(target + 1, 0));

        // base row: index 0
        dp[0][0] = (arr[0] == 0) ? 2 : 1;                         // lo ya mat lo (zero) / mat lo
        if (arr[0] != 0 && arr[0] <= target) dp[0][arr[0]] = 1;   // sirf arr[0] lo

        // row by row bharo
        for (int i = 1; i < n; i++) {
            for (int t = 0; t <= target; t++) {
                int notTake = dp[i - 1][t];
                int take = 0;
                if (arr[i] <= t) take = dp[i - 1][t - arr[i]];
                dp[i][t] = (notTake + take) % MOD;
            }
        }
        return dp[n - 1][target];
    }
};
