import java.util.*;

class Solution {
    public int maximalRectangle(char[][] matrix) {
        int n = matrix.length, m = matrix[0].length, best = 0;

        // Step 1: har top-left aur har bottom-right → sab '1'?
        for (int r1 = 0; r1 < n; r1++)
            for (int c1 = 0; c1 < m; c1++)
                for (int r2 = r1; r2 < n; r2++)
                    for (int c2 = c1; c2 < m; c2++) {
                        boolean ok = true;
                        for (int r = r1; r <= r2 && ok; r++)
                            for (int c = c1; c <= c2; c++)
                                if (matrix[r][c] == '0') {
                                    ok = false;
                                    break;
                                }
                        if (ok) best = Math.max(best, (r2 - r1 + 1) * (c2 - c1 + 1));
                    }
        return best;
    }
}
