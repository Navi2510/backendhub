import java.util.*;

class Solution {
    public int frogJump(int[] heights) {
        return f(heights.length - 1, heights);
    }

    // f(i) = stair 0 se stair i tak minimum energy
    private int f(int i, int[] h) {
        // Step 1: base → stair 0 pe energy 0
        if (i == 0) return 0;

        // Step 2: i-1 se ek jump
        int one = f(i - 1, h) + Math.abs(h[i] - h[i - 1]);

        // Step 3: i-2 se do ka jump (agar i > 1)
        int two = Integer.MAX_VALUE;
        if (i > 1) two = f(i - 2, h) + Math.abs(h[i] - h[i - 2]);

        return Math.min(one, two);
    }
}
