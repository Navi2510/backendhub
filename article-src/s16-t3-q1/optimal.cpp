class Solution {
public:
    int ninjaTraining(vector<vector<int>>& points) {
        int n = points.size();
        vector<vector<int>> dp(n, vector<int>(4, 0));

        // Step 1: base day 0 → har 'last' ke liye baaki tasks me max
        dp[0][0] = max(points[0][1], points[0][2]);
        dp[0][1] = max(points[0][0], points[0][2]);
        dp[0][2] = max(points[0][0], points[0][1]);
        dp[0][3] = max({points[0][0], points[0][1], points[0][2]});

        // Step 2: day 1 se aage: dp[day][last] = max over t != last of p[day][t] + dp[day-1][t]
        for (int day = 1; day < n; day++) {
            for (int last = 0; last < 4; last++) {
                dp[day][last] = 0;
                for (int t = 0; t < 3; t++)
                    if (t != last) dp[day][last] = max(dp[day][last], points[day][t] + dp[day - 1][t]);
            }
        }
        return dp[n - 1][3];
    }
};
