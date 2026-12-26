class Solution {
public:
    int longestPalindromeSubseq(string s) {
        // Step 0: palindrome subsequence = s aur reverse(s) ka LCS
        string r = string(s.rbegin(), s.rend());
        int n = (int)s.size(), m = (int)r.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));   // row 0 aur col 0 = 0 (base)

        // Step 1: i, j = 1 se bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s[i - 1] == r[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int lcs = dp[n][m];
        return lcs;
    }
};
