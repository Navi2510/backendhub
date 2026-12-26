class Solution {
public:
    int frogJump(vector<int>& heights) {
        int n = heights.size();

        // Step 1: prev = dp[i-1], prev2 = dp[i-2]
        int prev = 0, prev2 = 0;

        for (int i = 1; i < n; i++) {
            int one = prev + abs(heights[i] - heights[i - 1]);
            int two = INT_MAX;
            if (i > 1) two = prev2 + abs(heights[i] - heights[i - 2]);
            int cur = min(one, two);

            // Step 2: aage khiskao
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};
