class Solution {
public:
    int cherryPickup(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(m, vector<int>(m, -1)));
        return f(0, 0, m - 1, grid, dp);
    }

    int f(int i, int j1, int j2, vector<vector<int>>& g, vector<vector<vector<int>>>& dp) {
        int n = g.size(), m = g[0].size();
        if (j1 < 0 || j1 >= m || j2 < 0 || j2 >= m) return -1e8;

        if (dp[i][j1][j2] != -1) return dp[i][j1][j2];   // Step 1: pehle se pata
        int here = (j1 == j2) ? g[i][j1] : g[i][j1] + g[i][j2];
        if (i == n - 1) return dp[i][j1][j2] = here;
        int best = -1e8;
        for (int d1 = -1; d1 <= 1; d1++)
            for (int d2 = -1; d2 <= 1; d2++)
                best = max(best, here + f(i + 1, j1 + d1, j2 + d2, g, dp));
        return dp[i][j1][j2] = best;
    }
};
