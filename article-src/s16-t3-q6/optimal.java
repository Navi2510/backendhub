import java.util.*;

class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length;
        int[][] dp = new int[n][m];

        // Step 1: base → row 0
        for (int j = 0; j < m; j++) dp[0][j] = matrix[0][j];

        // Step 2: har cell = apni value + upar ke teen me se min
        for (int i = 1; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int up = dp[i - 1][j];
                int ul = j > 0 ? dp[i - 1][j - 1] : (int) 1e9;
                int ur = j < m - 1 ? dp[i - 1][j + 1] : (int) 1e9;
                dp[i][j] = matrix[i][j] + Math.min(up, Math.min(ul, ur));
            }
        }

        // Step 3: last row ka min
        int best = Integer.MAX_VALUE;
        for (int j = 0; j < m; j++) best = Math.min(best, dp[n - 1][j]);
        return best;
    }
}
