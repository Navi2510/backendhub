import java.util.*;

class Solution {
    public boolean isMatch(String s, String p) {
        int n = p.length(), m = s.length();
        int[][] dp = new int[n + 1][m + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(n, m, p, s, dp);
    }

    private boolean f(int i, int j, String p, String s, int[][] dp) {
        if (i == 0 && j == 0) return true;
        if (i == 0) return false;
        if (j == 0) {
            for (int k = 0; k < i; k++)
                if (p.charAt(k) != '*') return false;
            return true;
        }

        if (dp[i][j] != -1) return dp[i][j] == 1;   // Step 1: pehle se pata

        // Step 2: match / '?' / '*'
        boolean res;
        if (p.charAt(i - 1) == s.charAt(j - 1) || p.charAt(i - 1) == '?') res = f(i - 1, j - 1, p, s, dp);
        else if (p.charAt(i - 1) == '*') res = f(i - 1, j, p, s, dp) || f(i, j - 1, p, s, dp);
        else res = false;
        dp[i][j] = res ? 1 : 0;
        return res;
    }
}
