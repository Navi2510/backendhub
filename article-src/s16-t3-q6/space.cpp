class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();

        // Step 1: prev = upar wali row ka dp
        vector<int> prev = matrix[0];

        for (int i = 1; i < n; i++) {
            vector<int> cur(m);
            for (int j = 0; j < m; j++) {
                int up = prev[j];
                int ul = j > 0 ? prev[j - 1] : (int)1e9;
                int ur = j < m - 1 ? prev[j + 1] : (int)1e9;
                cur[j] = matrix[i][j] + min({up, ul, ur});
            }

            prev = cur;   // Step 2: aage
        }
        return *min_element(prev.begin(), prev.end());
    }
};
