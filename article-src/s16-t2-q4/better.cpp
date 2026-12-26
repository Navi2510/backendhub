class Solution {
public:
    int rob(vector<int>& nums) {
        int n = nums.size();
        vector<int> dp(n, -1);
        return f(n - 1, nums, dp);
    }

    int f(int i, vector<int>& a, vector<int>& dp) {
        if (i == 0) return a[0];
        if (i < 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: pick / not pick, max store
        int pick = a[i] + f(i - 2, a, dp);
        int notPick = f(i - 1, a, dp);
        return dp[i] = max(pick, notPick);
    }
};
