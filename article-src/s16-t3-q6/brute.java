import java.util.*;

class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length, m = matrix[0].length, best = Integer.MAX_VALUE;

        // Step 1: last row ka har cell ending point ho sakta hai
        for (int j = 0; j < m; j++) best = Math.min(best, f(n - 1, j, matrix));
        return best;
    }

    // f(i, j) = row 0 se (i, j) tak min falling sum
    private int f(int i, int j, int[][] a) {
        // Step 2: bahar → bahut bada; row 0 → apni value
        if (j < 0 || j >= a[0].length) return (int) 1e9;
        if (i == 0) return a[0][j];

        // Step 3: upar se teen jagah se aa sakte: up-left, up, up-right
        int up = f(i - 1, j, a), ul = f(i - 1, j - 1, a), ur = f(i - 1, j + 1, a);
        return a[i][j] + Math.min(up, Math.min(ul, ur));
    }
}
