class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<int> prev(n, 0);

        for (int i = 0; i < m; i++) {
            vector<int> cur(n, 0);
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 1) cur[j] = 0;
                else if (i == 0 && j == 0) cur[j] = 1;
                else cur[j] = (i > 0 ? prev[j] : 0) + (j > 0 ? cur[j - 1] : 0);
            }

            // Step 1: agli row ke liye
            prev = cur;
        }
        return prev[n - 1];
    }
};
