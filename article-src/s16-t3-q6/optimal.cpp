class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, 0));

        // Step 1: base → row 0
        for (int j = 0; j < m; j++) dp[0][j] = matrix[0][j];

        // Step 2: har cell = apni value + upar ke teen me se min
        for (int i = 1; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int up = dp[i - 1][j];
                int ul = j > 0 ? dp[i - 1][j - 1] : (int)1e9;
                int ur = j < m - 1 ? dp[i - 1][j + 1] : (int)1e9;
                dp[i][j] = matrix[i][j] + min({up, ul, ur});
            }
        }

        // Step 3: last row ka min
        return *min_element(dp[n - 1].begin(), dp[n - 1].end());
    }
};
