class Solution {
public:
    int maxSumAfterPartitioning(vector<int>& arr, int k) {
        int n = (int)arr.size();
        vector<int> dp(n + 1, 0);   // dp[n] = 0

        // Step 1: i peeche se
        for (int i = n - 1; i >= 0; i--) {
            int len = 0, maxEl = INT_MIN, best = INT_MIN;
            for (int j = i; j < min(n, i + k); j++) {
                len++;
                maxEl = max(maxEl, arr[j]);
                best = max(best, len * maxEl + dp[j + 1]);
            }
            dp[i] = best;
        }
        return dp[0];
    }
};
