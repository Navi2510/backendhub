class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size(), best = INT_MAX;
        vector<vector<int>> dp(n, vector<int>(m, INT_MIN));
        for (int j = 0; j < m; j++) best = min(best, f(n - 1, j, matrix, dp));
        return best;
    }

    int f(int i, int j, vector<vector<int>>& a, vector<vector<int>>& dp) {
        if (j < 0 || j >= (int)a[0].size()) return 1e9;
        if (i == 0) return a[0][j];

        if (dp[i][j] != INT_MIN) return dp[i][j];   // Step 1: pehle se pata (values negative bhi ho sakti, isliye INT_MIN)
        int up = f(i - 1, j, a, dp), ul = f(i - 1, j - 1, a, dp), ur = f(i - 1, j + 1, a, dp);
        return dp[i][j] = a[i][j] + min({up, ul, ur});
    }
};
