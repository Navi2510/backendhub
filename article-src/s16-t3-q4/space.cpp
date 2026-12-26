class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<int> prev(n, 0);

        for (int i = 0; i < m; i++) {
            vector<int> cur(n, 0);
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) {
                    cur[j] = grid[0][0];
                    continue;
                }
                int up = i > 0 ? grid[i][j] + prev[j] : (int)1e9;
                int left = j > 0 ? grid[i][j] + cur[j - 1] : (int)1e9;
                cur[j] = min(up, left);
            }

            // Step 1: agli row ke liye upar wali
            prev = cur;
        }
        return prev[n - 1];
    }
};
