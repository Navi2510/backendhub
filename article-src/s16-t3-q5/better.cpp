class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        return f(0, 0, triangle, dp);
    }

    int f(int i, int j, vector<vector<int>>& t, vector<vector<int>>& dp) {
        if (i == (int)t.size() - 1) return t[i][j];

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata
        int down = t[i][j] + f(i + 1, j, t, dp);
        int diag = t[i][j] + f(i + 1, j + 1, t, dp);
        return dp[i][j] = min(down, diag);
    }
};
