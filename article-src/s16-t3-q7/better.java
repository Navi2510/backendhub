import java.util.*;

class Solution {
    public int cherryPickup(int[][] grid) {
        int n = grid.length, m = grid[0].length;
        int[][][] dp = new int[n][m][m];
        for (int[][] a : dp)
            for (int[] row : a) Arrays.fill(row, -1);
        return f(0, 0, m - 1, grid, dp);
    }

    private int f(int i, int j1, int j2, int[][] g, int[][][] dp) {
        int n = g.length, m = g[0].length;
        if (j1 < 0 || j1 >= m || j2 < 0 || j2 >= m) return (int) -1e8;

        if (dp[i][j1][j2] != -1) return dp[i][j1][j2];   // Step 1: pehle se pata
        int here = (j1 == j2) ? g[i][j1] : g[i][j1] + g[i][j2];
        if (i == n - 1) return dp[i][j1][j2] = here;
        int best = (int) -1e8;
        for (int d1 = -1; d1 <= 1; d1++)
            for (int d2 = -1; d2 <= 1; d2++)
                best = Math.max(best, here + f(i + 1, j1 + d1, j2 + d2, g, dp));
        return dp[i][j1][j2] = best;
    }
}
