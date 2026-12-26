class Solution {
public:
    int numDistinct(string s, string t) {
        int n = (int)s.size(), m = (int)t.size();
        vector<vector<unsigned long long>> dp(n + 1, vector<unsigned long long>(m + 1, 0));

        // Step 1: base → col 0 = 1 (khaali t hamesha 1 baar), row 0 baaki 0
        for (int i = 0; i <= n; i++) dp[i][0] = 1;

        // Step 2: bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s[i - 1] == t[j - 1]) dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j];
                else dp[i][j] = dp[i - 1][j];
            }
        }
        return (int)dp[n][m];
    }
};
