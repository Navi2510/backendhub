class Solution {
public:
    int cherryPickup(vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();

        // Step 1: front = neeche wali row ka 2D dp
        vector<vector<int>> front(m, vector<int>(m));
        for (int j1 = 0; j1 < m; j1++)
            for (int j2 = 0; j2 < m; j2++)
                front[j1][j2] = (j1 == j2) ? grid[n - 1][j1] : grid[n - 1][j1] + grid[n - 1][j2];

        for (int i = n - 2; i >= 0; i--) {
            vector<vector<int>> cur(m, vector<int>(m));
            for (int j1 = 0; j1 < m; j1++) {
                for (int j2 = 0; j2 < m; j2++) {
                    int here = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
                    int best = -1e8;
                    for (int d1 = -1; d1 <= 1; d1++) {
                        for (int d2 = -1; d2 <= 1; d2++) {
                            int a = j1 + d1, b = j2 + d2;
                            if (a >= 0 && a < m && b >= 0 && b < m) best = max(best, here + front[a][b]);
                        }
                    }
                    cur[j1][j2] = best;
                }
            }

            front = cur;   // Step 2: aage (upar) badho
        }
        return front[0][m - 1];
    }
};
