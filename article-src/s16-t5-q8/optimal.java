import java.util.*;

class Solution {
    public int numDistinct(String s, String t) {
        int n = s.length(), m = t.length();
        long[][] dp = new long[n + 1][m + 1];

        // Step 1: base → col 0 = 1 (khaali t hamesha 1 baar), row 0 baaki 0
        for (int i = 0; i <= n; i++) dp[i][0] = 1;

        // Step 2: bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s.charAt(i - 1) == t.charAt(j - 1)) dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j];
                else dp[i][j] = dp[i - 1][j];
            }
        }
        return (int) dp[n][m];
    }
}
