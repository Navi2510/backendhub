class Solution {
public:
    int longestCommonSubstr(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size(), ans = 0;
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));   // dp[i][j] = s1[..i-1] aur s2[..j-1] pe khatam common substring

        // Step 1: match → diagonal + 1, mismatch → 0 (substring toot gaya)
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) {
                    dp[i][j] = 1 + dp[i - 1][j - 1];

                    ans = max(ans, dp[i][j]);   // Step 2: kahin bhi khatam ho sakta → max track
                } else {
                    dp[i][j] = 0;
                }
            }
        }
        return ans;
    }
};
