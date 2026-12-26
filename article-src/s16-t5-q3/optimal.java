import java.util.*;

class Solution {
    public int longestCommonSubstr(String s1, String s2) {
        int n = s1.length(), m = s2.length(), ans = 0;
        int[][] dp = new int[n + 1][m + 1];   // dp[i][j] = s1[..i-1] aur s2[..j-1] pe khatam common substring

        // Step 1: match → diagonal + 1, mismatch → 0 (substring toot gaya)
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1.charAt(i - 1) == s2.charAt(j - 1)) {
                    dp[i][j] = 1 + dp[i - 1][j - 1];

                    ans = Math.max(ans, dp[i][j]);   // Step 2: kahin bhi khatam ho sakta → max track
                } else {
                    dp[i][j] = 0;
                }
            }
        }
        return ans;
    }
}
