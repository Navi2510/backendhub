import java.util.*;

class Solution {
    public int minCost(int n, int[] cuts) {
        int c = cuts.length;

        Arrays.sort(cuts);   // Step 0: sort → cuts independent ho jaate
        int[] pos = new int[c + 2];
        pos[0] = 0;   // dono ends add
        pos[c + 1] = n;
        for (int i = 0; i < c; i++) pos[i + 1] = cuts[i];
        int[][] dp = new int[c + 2][c + 2];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(1, c, pos, dp);
    }

    private int f(int i, int j, int[] pos, int[][] dp) {
        if (i > j) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: har cut pehla, min store
        int mini = Integer.MAX_VALUE;
        for (int k = i; k <= j; k++) {
            int cost = pos[j + 1] - pos[i - 1] + f(i, k - 1, pos, dp) + f(k + 1, j, pos, dp);
            mini = Math.min(mini, cost);
        }
        return dp[i][j] = mini;
    }
}
