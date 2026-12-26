class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int n = (int)text1.size(), m = (int)text2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));
        int lcs = f(n, m, text1, text2, dp);
        return lcs;
    }

    int f(int i, int j, string s1, string s2, vector<vector<int>>& dp) {
        if (i == 0 || j == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → diagonal + 1, warna max(upar, left)
        if (s1[i - 1] == s2[j - 1]) return dp[i][j] = 1 + f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = max(f(i - 1, j, s1, s2, dp), f(i, j - 1, s1, s2, dp));
    }
};
