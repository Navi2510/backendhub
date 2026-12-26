import java.util.*;

class Solution {
    public int ninjaTraining(int[][] points) {
        int n = points.length;
        int[][] dp = new int[n][4];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(n - 1, 3, points, dp);
    }

    private int f(int day, int last, int[][] p, int[][] dp) {
        if (dp[day][last] != -1) return dp[day][last];   // Step 1: pehle se pata
        if (day == 0) {
            int best = 0;
            for (int t = 0; t < 3; t++)
                if (t != last) best = Math.max(best, p[0][t]);
            return dp[day][last] = best;
        }

        // Step 2: har allowed task try, max store
        int best = 0;
        for (int t = 0; t < 3; t++) {
            if (t == last) continue;
            best = Math.max(best, p[day][t] + f(day - 1, t, p, dp));
        }
        return dp[day][last] = best;
    }
}
