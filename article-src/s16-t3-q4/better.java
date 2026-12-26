import java.util.*;

class Solution {
    public int minPathSum(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] dp = new int[m][n];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(m - 1, n - 1, grid, dp);
    }

    private int f(int i, int j, int[][] g, int[][] dp) {
        if (i == 0 && j == 0) return g[0][0];
        if (i < 0 || j < 0) return (int) 1e9;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata
        int up = g[i][j] + f(i - 1, j, g, dp);
        int left = g[i][j] + f(i, j - 1, g, dp);
        return dp[i][j] = Math.min(up, left);
    }
}
