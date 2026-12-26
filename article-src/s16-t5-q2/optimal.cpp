class Solution {
public:
    string printLCS(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));

        // Step 1: normal LCS table
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }

        // Step 2: (n, m) se peeche chalo
        string sb = "";
        int i = n, j = m;
        while (i > 0 && j > 0) {
            if (s1[i - 1] == s2[j - 1]) {
                sb += s1[i - 1];   // match → ye char LCS me, diagonal jao
                i--;
                j--;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                i--;   // upar wala bada → upar jao
            } else {
                j--;   // warna left jao
            }
        }
        reverse(sb.begin(), sb.end());
        return sb;   // ulta bana tha → reverse
    }
};
