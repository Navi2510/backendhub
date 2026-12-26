import java.util.*;

class Solution {
    public int minPathSum(int[][] grid) {
        return f(grid.length - 1, grid[0].length - 1, grid);
    }

    private int f(int i, int j, int[][] g) {
        // Step 1: base start; bahar → bahut bada (kabhi choose na ho)
        if (i == 0 && j == 0) return g[0][0];
        if (i < 0 || j < 0) return (int) 1e9;

        // Step 2: upar ya left se aaye, sasta wala + current cell
        int up = g[i][j] + f(i - 1, j, g);
        int left = g[i][j] + f(i, j - 1, g);
        return Math.min(up, left);
    }
}
