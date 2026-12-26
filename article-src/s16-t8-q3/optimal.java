import java.util.*;

class Solution {
    public int minCost(int n, int[] cuts) {
        int c = cuts.length;

        Arrays.sort(cuts);   // Step 0: sort → cuts independent ho jaate
        int[] pos = new int[c + 2];
        pos[0] = 0;   // dono ends add
        pos[c + 1] = n;
        for (int i = 0; i < c; i++) pos[i + 1] = cuts[i];
        int[][] dp = new int[c + 2][c + 2];   // i > j → 0

        // Step 1: i peeche se, j aage se
        for (int i = c; i >= 1; i--) {
            for (int j = i; j <= c; j++) {
                int mini = Integer.MAX_VALUE;
                for (int k = i; k <= j; k++) {
                    int cost = pos[j + 1] - pos[i - 1] + dp[i][k - 1] + dp[k + 1][j];
                    mini = Math.min(mini, cost);
                }
                dp[i][j] = mini;
            }
        }
        return dp[1][c];
    }
}
