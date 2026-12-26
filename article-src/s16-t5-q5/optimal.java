import java.util.*;

class Solution {
    public int minInsertions(String s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        String r = new StringBuilder(s).reverse().toString();
        int n = s.length(), m = r.length();
        int[][] dp = new int[n + 1][m + 1];   // row 0 aur col 0 = 0 (base)

        // Step 1: i, j = 1 se bharo
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s.charAt(i - 1) == r.charAt(j - 1)) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int lcs = dp[n][m];
        return s.length() - lcs;
    }
}
