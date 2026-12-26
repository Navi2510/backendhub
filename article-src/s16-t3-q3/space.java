import java.util.*;

class Solution {
    public int uniquePathsWithObstacles(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] prev = new int[n];

        for (int i = 0; i < m; i++) {
            int[] cur = new int[n];
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 1) cur[j] = 0;
                else if (i == 0 && j == 0) cur[j] = 1;
                else cur[j] = (i > 0 ? prev[j] : 0) + (j > 0 ? cur[j - 1] : 0);
            }

            // Step 1: agli row ke liye
            prev = cur;
        }
        return prev[n - 1];
    }
}
