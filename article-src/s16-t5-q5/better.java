import java.util.*;

class Solution {
    public int minInsertions(String s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        String r = new StringBuilder(s).reverse().toString();
        int n = s.length(), m = r.length();
        int[][] dp = new int[n + 1][m + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        int lcs = f(n, m, s, r, dp);
        return s.length() - lcs;
    }

    private int f(int i, int j, String s1, String s2, int[][] dp) {
        if (i == 0 || j == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → diagonal + 1, warna max(upar, left)
        if (s1.charAt(i - 1) == s2.charAt(j - 1)) return dp[i][j] = 1 + f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = Math.max(f(i - 1, j, s1, s2, dp), f(i, j - 1, s1, s2, dp));
    }
}
