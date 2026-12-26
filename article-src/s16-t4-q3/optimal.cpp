class Solution {
public:
    int minDifference(vector<int>& arr) {
        int n = (int)arr.size(), total = 0;
        for (int x : arr) total += x;

        // Step 1: subset-sum table target = total tak
        vector<vector<bool>> dp(n, vector<bool>(total + 1, false));
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (arr[0] <= total) dp[0][arr[0]] = true;
        for (int i = 1; i < n; i++) {
            for (int t = 1; t <= total; t++) {
                bool notTake = dp[i - 1][t];
                bool take = false;
                if (arr[i] <= t) take = dp[i - 1][t - arr[i]];
                dp[i][t] = take || notTake;
            }
        }

        // Step 2: last row me har true s1 → |total - 2·s1| ka min
        int mini = INT_MAX;
        for (int s1 = 0; s1 <= total; s1++) {
            if (dp[n - 1][s1]) mini = min(mini, abs(total - 2 * s1));
        }
        return mini;
    }
};
