import java.util.*;

class Solution {
    public int cherryPickup(int[][] grid) {
        int m = grid[0].length;
        return f(0, 0, m - 1, grid);
    }

    // f(i, j1, j2) = row i se neeche tak max cherries, Alice col j1 pe, Bob col j2 pe
    private int f(int i, int j1, int j2, int[][] g) {
        int n = g.length, m = g[0].length;

        // Step 1: grid ke bahar → bahut chhota (ye raasta kabhi na chune)
        if (j1 < 0 || j1 >= m || j2 < 0 || j2 >= m) return (int) -1e8;

        // Step 2: same cell → ek hi baar gino
        int here = (j1 == j2) ? g[i][j1] : g[i][j1] + g[i][j2];
        if (i == n - 1) return here;

        // Step 3: dono ke 3-3 moves → 9 combinations
        int best = (int) -1e8;
        for (int d1 = -1; d1 <= 1; d1++)
            for (int d2 = -1; d2 <= 1; d2++)
                best = Math.max(best, here + f(i + 1, j1 + d1, j2 + d2, g));
        return best;
    }
}
