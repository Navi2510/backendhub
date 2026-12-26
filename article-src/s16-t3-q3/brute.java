import java.util.*;

class Solution {
    public int uniquePathsWithObstacles(int[][] grid) {
        return f(grid.length - 1, grid[0].length - 1, grid);
    }

    private int f(int i, int j, int[][] g) {
        // Step 1: bahar ya obstacle → 0 raaste
        if (i < 0 || j < 0 || g[i][j] == 1) return 0;
        if (i == 0 && j == 0) return 1;

        // Step 2: up + left
        return f(i - 1, j, g) + f(i, j - 1, g);
    }
}
