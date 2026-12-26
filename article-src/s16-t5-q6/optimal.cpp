class Solution {
public:
    int minDistance(string word1, string word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = (int)word1.size(), m = (int)word2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));   // row 0 aur col 0 = 0 (base)

        // Step 1: i, j = 1 se bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (word1[i - 1] == word2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int lcs = dp[n][m];
        return (int)word1.size() + (int)word2.size() - 2 * lcs;
    }
};
