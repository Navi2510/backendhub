class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<vector<int>> dp(n, vector<int>(n, 0));

        // Step 1: base → last row = apni values
        for (int j = 0; j < n; j++) dp[n - 1][j] = triangle[n - 1][j];

        // Step 2: neeche se upar: dp[i][j] = t[i][j] + min(dp[i+1][j], dp[i+1][j+1])
        for (int i = n - 2; i >= 0; i--)
            for (int j = 0; j <= i; j++)
                dp[i][j] = triangle[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1]);
        return dp[0][0];
    }
};
