class Solution {
public:
    int maxSumAfterPartitioning(vector<int>& arr, int k) {
        int n = (int)arr.size();
        vector<int> dp(n, -1);
        return f(0, arr, k, dp);
    }

    int f(int i, vector<int>& arr, int k, vector<int>& dp) {
        int n = (int)arr.size();
        if (i == n) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: har part length try, max store
        int len = 0, maxEl = INT_MIN, best = INT_MIN;
        for (int j = i; j < min(n, i + k); j++) {
            len++;
            maxEl = max(maxEl, arr[j]);
            best = max(best, len * maxEl + f(j + 1, arr, k, dp));
        }
        return dp[i] = best;
    }
};
