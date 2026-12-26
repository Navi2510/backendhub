class Solution {
public:
    bool canPartition(vector<int>& nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        int n = (int)nums.size();
        vector<vector<bool>> dp(n, vector<bool>(target + 1, false));
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (nums[0] <= target) dp[0][nums[0]] = true;

        // Step 3: subset-sum table
        for (int i = 1; i < n; i++) {
            for (int t = 1; t <= target; t++) {
                bool notTake = dp[i - 1][t];
                bool take = false;
                if (nums[i] <= t) take = dp[i - 1][t - nums[i]];
                dp[i][t] = take || notTake;
            }
        }
        return dp[n - 1][target];
    }
};
