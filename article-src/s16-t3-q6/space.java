import java.util.*;

class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length;

        // Step 1: prev = upar wali row ka dp
        int[] prev = matrix[0].clone();

        for (int i = 1; i < n; i++) {
            int[] cur = new int[m];
            for (int j = 0; j < m; j++) {
                int up = prev[j];
                int ul = j > 0 ? prev[j - 1] : (int) 1e9;
                int ur = j < m - 1 ? prev[j + 1] : (int) 1e9;
                cur[j] = matrix[i][j] + Math.min(up, Math.min(ul, ur));
            }

            prev = cur;   // Step 2: aage
        }

        int best = Integer.MAX_VALUE;
        for (int v : prev) best = Math.min(best, v);
        return best;
    }
}
