import java.util.*;

class Solution {
    public int maximalRectangle(char[][] matrix) {
        int n = matrix.length, m = matrix[0].length, best = 0;
        int[] height = new int[m];

        // Step 1: har row ko base maan ke histogram banao
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (matrix[i][j] == '1') height[j]++;
                else height[j] = 0;
            }

            // Step 2: histogram ka largest rectangle (monotonic stack)
            best = Math.max(best, largestHistogram(height));
        }
        return best;
    }

    private int largestHistogram(int[] h) {
        int m = h.length, best = 0;
        int[] st = new int[m + 1];   // stack of indices
        int top = -1;
        for (int i = 0; i <= m; i++) {
            int cur = (i == m) ? 0 : h[i];   // end pe 0 → sab pop
            while (top >= 0 && h[st[top]] >= cur) {
                int height = h[st[top]];
                top--;
                int left = (top >= 0) ? st[top] : -1;   // previous smaller
                best = Math.max(best, height * (i - left - 1));
            }
            top++;
            st[top] = i;
        }
        return best;
    }
}
