import java.util.*;

class Solution {
    public int minDistance(String word1, String word2) {
        int n = word1.length(), m = word2.length();
        int[][] dp = new int[n + 1][m + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(n, m, word1, word2, dp);
    }

    private int f(int i, int j, String s1, String s2, int[][] dp) {
        if (i == 0) return j;
        if (j == 0) return i;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: same → diagonal; warna 1 + min(3 ops)
        if (s1.charAt(i - 1) == s2.charAt(j - 1)) return dp[i][j] = f(i - 1, j - 1, s1, s2, dp);
        int ins = f(i, j - 1, s1, s2, dp);
        int del = f(i - 1, j, s1, s2, dp);
        int rep = f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = 1 + Math.min(ins, Math.min(del, rep));
    }
}
