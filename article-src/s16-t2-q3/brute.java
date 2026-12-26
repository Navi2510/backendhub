import java.util.*;

class Solution {
    public int frogJumpK(int[] heights, int k) {
        return f(heights.length - 1, heights, k);
    }

    private int f(int i, int[] h, int k) {
        // Step 1: base → stair 0
        if (i == 0) return 0;

        // Step 2: pichhli k stairs me se har ek se jump try karo
        int best = Integer.MAX_VALUE;
        for (int j = 1; j <= k; j++) {
            if (i - j < 0) break;
            best = Math.min(best, f(i - j, h, k) + Math.abs(h[i] - h[i - j]));
        }
        return best;
    }
}
