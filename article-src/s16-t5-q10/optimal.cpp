class Solution {
public:
    bool isMatch(string s, string p) {
        int n = (int)p.size(), m = (int)s.size();
        vector<vector<bool>> dp(n + 1, vector<bool>(m + 1, false));

        // Step 1: base → dp[0][0] = true; col 0 = prefix sirf '*'
        dp[0][0] = true;
        for (int i = 1; i <= n; i++) dp[i][0] = dp[i - 1][0] && p[i - 1] == '*';

        // Step 2: bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (p[i - 1] == s[j - 1] || p[i - 1] == '?') dp[i][j] = dp[i - 1][j - 1];
                else if (p[i - 1] == '*') dp[i][j] = dp[i - 1][j] || dp[i][j - 1];
                else dp[i][j] = false;
            }
        }
        return dp[n][m];
    }
};
