import java.util.*;

class Solution {
    public boolean isMatch(String s, String p) {
        int n = p.length(), m = s.length();
        boolean[][] dp = new boolean[n + 1][m + 1];

        // Step 1: base → dp[0][0] = true; col 0 = prefix sirf '*'
        dp[0][0] = true;
        for (int i = 1; i <= n; i++) dp[i][0] = dp[i - 1][0] && p.charAt(i - 1) == '*';

        // Step 2: bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (p.charAt(i - 1) == s.charAt(j - 1) || p.charAt(i - 1) == '?') dp[i][j] = dp[i - 1][j - 1];
                else if (p.charAt(i - 1) == '*') dp[i][j] = dp[i - 1][j] || dp[i][j - 1];
                else dp[i][j] = false;
            }
        }
        return dp[n][m];
    }
}
