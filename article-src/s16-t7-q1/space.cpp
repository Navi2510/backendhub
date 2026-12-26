class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        int n = (int)nums.size();
        vector<int> next(n + 1, 0);   // dp[ind + 1]

        // Step 1: sirf agli row chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            vector<int> cur(n + 1, 0);
            for (int prev = ind - 1; prev >= -1; prev--) {
                int len = next[prev + 1];
                if (prev == -1 || nums[ind] > nums[prev]) len = max(len, 1 + next[ind + 1]);
                cur[prev + 1] = len;
            }
            next = cur;
        }
        return next[0];
    }
};
