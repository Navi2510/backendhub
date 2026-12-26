class Solution {
public:
    int frogJump(vector<int>& heights) {
        int n = heights.size();
        vector<int> dp(n);

        // Step 1: base dp[0] = 0
        dp[0] = 0;

        // Step 2: har stair ke liye dono pichhli stairs se aao, min lo
        for (int i = 1; i < n; i++) {
            int one = dp[i - 1] + abs(heights[i] - heights[i - 1]);
            int two = INT_MAX;
            if (i > 1) two = dp[i - 2] + abs(heights[i] - heights[i - 2]);
            dp[i] = min(one, two);
        }
        return dp[n - 1];
    }
};
