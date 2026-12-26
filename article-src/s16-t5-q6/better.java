import java.util.*;

class Solution {
    public int minDistance(String word1, String word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = word1.length(), m = word2.length();
        int[][] dp = new int[n + 1][m + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        int lcs = f(n, m, word1, word2, dp);
        return word1.length() + word2.length() - 2 * lcs;
    }

    private int f(int i, int j, String s1, String s2, int[][] dp) {
        if (i == 0 || j == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → diagonal + 1, warna max(upar, left)
        if (s1.charAt(i - 1) == s2.charAt(j - 1)) return dp[i][j] = 1 + f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = Math.max(f(i - 1, j, s1, s2, dp), f(i, j - 1, s1, s2, dp));
    }
}
