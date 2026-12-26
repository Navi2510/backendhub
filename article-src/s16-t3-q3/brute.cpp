class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) {
        return f(grid.size() - 1, grid[0].size() - 1, grid);
    }

    int f(int i, int j, vector<vector<int>>& g) {
        // Step 1: bahar ya obstacle → 0 raaste
        if (i < 0 || j < 0 || g[i][j] == 1) return 0;
        if (i == 0 && j == 0) return 1;

        // Step 2: up + left
        return f(i - 1, j, g) + f(i, j - 1, g);
    }
};
