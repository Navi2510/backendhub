import java.util.*;

class Solution {
    public int frogJump(int[] heights) {
        int n = heights.length;
        int[] dp = new int[n];
        Arrays.fill(dp, -1);
        return f(n - 1, heights, dp);
    }

    private int f(int i, int[] h, int[] dp) {
        if (i == 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: dono jumps try karo, min store karo
        int one = f(i - 1, h, dp) + Math.abs(h[i] - h[i - 1]);
        int two = Integer.MAX_VALUE;
        if (i > 1) two = f(i - 2, h, dp) + Math.abs(h[i] - h[i - 2]);
        return dp[i] = Math.min(one, two);
    }
}
