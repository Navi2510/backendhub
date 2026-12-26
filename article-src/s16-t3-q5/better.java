import java.util.*;

class Solution {
    public int minimumTotal(List<List<Integer>> triangle) {
        int n = triangle.size();
        int[][] dp = new int[n][n];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(0, 0, triangle, dp);
    }

    private int f(int i, int j, List<List<Integer>> t, int[][] dp) {
        if (i == t.size() - 1) return t.get(i).get(j);

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata
        int down = t.get(i).get(j) + f(i + 1, j, t, dp);
        int diag = t.get(i).get(j) + f(i + 1, j + 1, t, dp);
        return dp[i][j] = Math.min(down, diag);
    }
}
