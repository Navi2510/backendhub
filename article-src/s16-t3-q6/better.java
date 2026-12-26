import java.util.*;

class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length, best = Integer.MAX_VALUE;
        int[][] dp = new int[n][m];
        for (int[] row : dp) Arrays.fill(row, Integer.MIN_VALUE);
        for (int j = 0; j < m; j++) best = Math.min(best, f(n - 1, j, matrix, dp));
        return best;
    }

    private int f(int i, int j, int[][] a, int[][] dp) {
        if (j < 0 || j >= a[0].length) return (int) 1e9;
        if (i == 0) return a[0][j];

        if (dp[i][j] != Integer.MIN_VALUE) return dp[i][j];   // Step 1: pehle se pata (values negative bhi ho sakti, isliye MIN_VALUE)
        int up = f(i - 1, j, a, dp), ul = f(i - 1, j - 1, a, dp), ur = f(i - 1, j + 1, a, dp);
        return dp[i][j] = a[i][j] + Math.min(up, Math.min(ul, ur));
    }
}
