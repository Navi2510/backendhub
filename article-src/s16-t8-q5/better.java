import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int countWays(String s) {
        int n = s.length();
        long[][][] dp = new long[n][n][2];
        for (long[][] a : dp)
            for (long[] b : a) Arrays.fill(b, -1);
        return (int) f(0, n - 1, 1, s, dp);
    }

    private long f(int i, int j, int isTrue, String s, long[][][] dp) {
        if (i == j) {
            if (isTrue == 1) return s.charAt(i) == 'T' ? 1 : 0;
            return s.charAt(i) == 'F' ? 1 : 0;
        }

        if (dp[i][j][isTrue] != -1) return dp[i][j][isTrue];   // Step 1: pehle se pata

        // Step 2: har operator k (odd index) pe todo
        long ways = 0;
        for (int k = i + 1; k < j; k += 2) {
            long lT = f(i, k - 1, 1, s, dp), lF = f(i, k - 1, 0, s, dp);
            long rT = f(k + 1, j, 1, s, dp), rF = f(k + 1, j, 0, s, dp);
            char op = s.charAt(k);
            if (op == '&') {
                if (isTrue == 1) ways += lT * rT;
                else ways += lT * rF + lF * rT + lF * rF;
            } else if (op == '|') {
                if (isTrue == 1) ways += lT * rT + lT * rF + lF * rT;
                else ways += lF * rF;
            } else {   // '^'
                if (isTrue == 1) ways += lT * rF + lF * rT;
                else ways += lT * rT + lF * rF;
            }
            ways %= MOD;
        }
        return dp[i][j][isTrue] = ways;
    }
}
