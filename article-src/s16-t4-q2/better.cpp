class Solution {
public:
    bool canPartition(vector<int>& nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        vector<vector<int>> dp((int)nums.size(), vector<int>(target + 1, -1));
        return f((int)nums.size() - 1, target, nums, dp);
    }

    bool f(int i, int target, vector<int>& arr, vector<vector<int>>& dp) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        if (dp[i][target] != -1) return dp[i][target] == 1;
        bool notTake = f(i - 1, target, arr, dp);
        bool take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        dp[i][target] = (take || notTake) ? 1 : 0;
        return take || notTake;
    }
};
