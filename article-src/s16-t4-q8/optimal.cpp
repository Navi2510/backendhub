class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        // Step 1: S1 - S2 = target, S1 + S2 = total → S2 = (total - target) / 2
        int total = 0;
        for (int x : nums) total += x;
        if (total - target < 0 || (total - target) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int s2 = (total - target) / 2;

        // Step 2: count table
        int n = (int)nums.size();
        vector<vector<int>> dp(n, vector<int>(s2 + 1, 0));

        // base row: index 0
        dp[0][0] = (nums[0] == 0) ? 2 : 1;                       // lo ya mat lo (zero) / mat lo
        if (nums[0] != 0 && nums[0] <= s2) dp[0][nums[0]] = 1;   // sirf nums[0] lo

        // row by row bharo
        for (int i = 1; i < n; i++) {
            for (int t = 0; t <= s2; t++) {
                int notTake = dp[i - 1][t];
                int take = 0;
                if (nums[i] <= t) take = dp[i - 1][t - nums[i]];
                dp[i][t] = notTake + take;
            }
        }
        return dp[n - 1][s2];
    }
};
