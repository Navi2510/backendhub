class Solution {
public:
    int rob(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];
        vector<int> dp1(n, -1), dp2(n, -1);

        // Step 1: dono ranges ka memo alag
        return max(f(n - 2, 0, nums, dp1), f(n - 1, 1, nums, dp2));
    }

    int f(int i, int lo, vector<int>& a, vector<int>& dp) {
        if (i == lo) return a[lo];
        if (i < lo) return 0;
        if (dp[i] != -1) return dp[i];
        int pick = a[i] + f(i - 2, lo, a, dp);
        int notPick = f(i - 1, lo, a, dp);
        return dp[i] = max(pick, notPick);
    }
};
