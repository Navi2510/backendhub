class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<vector<int>> dp(m, vector<int>(n, -1));
        return f(m - 1, n - 1, grid, dp);
    }

    int f(int i, int j, vector<vector<int>>& g, vector<vector<int>>& dp) {
        if (i < 0 || j < 0 || g[i][j] == 1) return 0;
        if (i == 0 && j == 0) return 1;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata
        return dp[i][j] = f(i - 1, j, g, dp) + f(i, j - 1, g, dp);
    }
};
