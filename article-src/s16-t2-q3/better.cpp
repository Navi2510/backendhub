class Solution {
public:
    int frogJumpK(vector<int>& heights, int k) {
        int n = heights.size();
        vector<int> dp(n, -1);
        return f(n - 1, heights, k, dp);
    }

    int f(int i, vector<int>& h, int k, vector<int>& dp) {
        if (i == 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: k jumps try, min store
        int best = INT_MAX;
        for (int j = 1; j <= k; j++) {
            if (i - j < 0) break;
            best = min(best, f(i - j, h, k, dp) + abs(h[i] - h[i - j]));
        }
        return dp[i] = best;
    }
};
