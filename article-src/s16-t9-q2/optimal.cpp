class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) {
        int n = (int)matrix.size(), m = (int)matrix[0].size(), count = 0;
        vector<vector<int>> dp(n, vector<int>(m, 0));   // dp[i][j] = (i, j) pe bottom-right wala sabse bada square

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                // Step 1: first row / col ya 0 → khud ki value
                if (i == 0 || j == 0 || matrix[i][j] == 0) dp[i][j] = matrix[i][j];

                // Step 2: warna 1 + min(upar, left, diagonal)
                else dp[i][j] = 1 + min(dp[i - 1][j], min(dp[i][j - 1], dp[i - 1][j - 1]));

                count += dp[i][j];   // Step 3: size s → s squares yahan khatam
            }
        }
        return count;
    }
};
