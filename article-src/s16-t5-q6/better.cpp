class Solution {
public:
    int minDistance(string word1, string word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = (int)word1.size(), m = (int)word2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));
        int lcs = f(n, m, word1, word2, dp);
        return (int)word1.size() + (int)word2.size() - 2 * lcs;
    }

    int f(int i, int j, string s1, string s2, vector<vector<int>>& dp) {
        if (i == 0 || j == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → diagonal + 1, warna max(upar, left)
        if (s1[i - 1] == s2[j - 1]) return dp[i][j] = 1 + f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = max(f(i - 1, j, s1, s2, dp), f(i, j - 1, s1, s2, dp));
    }
};
