import java.util.*;

class Solution {
    public int numDistinct(String s, String t) {
        int n = s.length(), m = t.length();
        long[][] dp = new long[n + 1][m + 1];
        for (long[] row : dp) Arrays.fill(row, -1);
        return (int) f(n, m, s, t, dp);
    }

    private long f(int i, int j, String s, String t, long[][] dp) {
        if (j == 0) return 1;
        if (i == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → use + skip; warna skip
        if (s.charAt(i - 1) == t.charAt(j - 1)) return dp[i][j] = f(i - 1, j - 1, s, t, dp) + f(i - 1, j, s, t, dp);
        return dp[i][j] = f(i - 1, j, s, t, dp);
    }
}
