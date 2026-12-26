class Solution {
public:
    int cherryPickup(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(m, vector<int>(m, 0)));

        // Step 1: base → last row
        for (int j1 = 0; j1 < m; j1++)
            for (int j2 = 0; j2 < m; j2++)
                dp[n - 1][j1][j2] = (j1 == j2) ? grid[n - 1][j1] : grid[n - 1][j1] + grid[n - 1][j2];

        // Step 2: neeche se upar, har (j1, j2) ke liye 9 moves
        for (int i = n - 2; i >= 0; i--) {
            for (int j1 = 0; j1 < m; j1++) {
                for (int j2 = 0; j2 < m; j2++) {
                    int here = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
                    int best = -1e8;
                    for (int d1 = -1; d1 <= 1; d1++) {
                        for (int d2 = -1; d2 <= 1; d2++) {
                            int a = j1 + d1, b = j2 + d2;
                            if (a >= 0 && a < m && b >= 0 && b < m) best = max(best, here + dp[i + 1][a][b]);
                        }
                    }
                    dp[i][j1][j2] = best;
                }
            }
        }
        return dp[0][0][m - 1];
    }
};
