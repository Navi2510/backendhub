class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        int n = (int)nums.size();
        // prev ko +1 shift (prev = -1 → column 0)
        vector<vector<int>> dp(n, vector<int>(n + 1, -1));
        return f(0, -1, nums, dp);
    }

    int f(int ind, int prev, vector<int>& nums, vector<vector<int>>& dp) {
        if (ind == (int)nums.size()) return 0;

        if (dp[ind][prev + 1] != -1) return dp[ind][prev + 1];   // Step 1: pehle se pata

        // Step 2: not take / take, store
        int len = f(ind + 1, prev, nums, dp);
        if (prev == -1 || nums[ind] > nums[prev]) len = max(len, 1 + f(ind + 1, ind, nums, dp));
        return dp[ind][prev + 1] = len;
    }
};
