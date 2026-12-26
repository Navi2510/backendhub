import java.util.*;

class Solution {
    public int uniquePaths(int m, int n) {
        // Step 1: sirf upar wali row chahiye → prev
        int[] prev = new int[n];

        for (int i = 0; i < m; i++) {
            int[] cur = new int[n];
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) {
                    cur[j] = 1;
                    continue;
                }
                int up = i > 0 ? prev[j] : 0;
                int left = j > 0 ? cur[j - 1] : 0;
                cur[j] = up + left;
            }

            // Step 2: ye row agli ke liye 'upar' ban jaati
            prev = cur;
        }
        return prev[n - 1];
    }
}
