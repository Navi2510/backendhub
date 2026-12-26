class Solution {
public:
    string shortestCommonSupersequence(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));

        // Step 1: normal LCS table
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }

        // Step 2: peeche chalo; common char ek baar, baaki dono ke chars bhi daalo
        string sb = "";
        int i = n, j = m;
        while (i > 0 && j > 0) {
            if (s1[i - 1] == s2[j - 1]) {
                sb += s1[i - 1];   // common → ek baar
                i--;
                j--;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                sb += s1[i - 1];   // s1 ka char chhod rahe → add karo
                i--;
            } else {
                sb += s2[j - 1];   // s2 ka char chhod rahe → add karo
                j--;
            }
        }

        // Step 3: bacha hua prefix bhi daalo
        while (i > 0) {
            sb += s1[i - 1];
            i--;
        }
        while (j > 0) {
            sb += s2[j - 1];
            j--;
        }
        reverse(sb.begin(), sb.end());
        return sb;
    }
};
