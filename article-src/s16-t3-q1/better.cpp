class Solution {
public:
    int ninjaTraining(vector<vector<int>>& points) {
        int n = points.size();
        vector<vector<int>> dp(n, vector<int>(4, -1));
        return f(n - 1, 3, points, dp);
    }

    int f(int day, int last, vector<vector<int>>& p, vector<vector<int>>& dp) {
        if (dp[day][last] != -1) return dp[day][last];   // Step 1: pehle se pata
        if (day == 0) {
            int best = 0;
            for (int t = 0; t < 3; t++)
                if (t != last) best = max(best, p[0][t]);
            return dp[day][last] = best;
        }

        // Step 2: har allowed task try, max store
        int best = 0;
        for (int t = 0; t < 3; t++) {
            if (t == last) continue;
            best = max(best, p[day][t] + f(day - 1, t, p, dp));
        }
        return dp[day][last] = best;
    }
};
