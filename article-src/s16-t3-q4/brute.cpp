class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        return f(grid.size() - 1, grid[0].size() - 1, grid);
    }

    int f(int i, int j, vector<vector<int>>& g) {
        // Step 1: base start; bahar → bahut bada (kabhi choose na ho)
        if (i == 0 && j == 0) return g[0][0];
        if (i < 0 || j < 0) return 1e9;

        // Step 2: upar ya left se aaye, sasta wala + current cell
        int up = g[i][j] + f(i - 1, j, g);
        int left = g[i][j] + f(i, j - 1, g);
        return min(up, left);
    }
};
