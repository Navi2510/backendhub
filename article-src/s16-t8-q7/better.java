import java.util.*;

class Solution {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.length;
        int[] dp = new int[n];
        Arrays.fill(dp, -1);
        return f(0, arr, k, dp);
    }

    private int f(int i, int[] arr, int k, int[] dp) {
        int n = arr.length;
        if (i == n) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: har part length try, max store
        int len = 0, maxEl = Integer.MIN_VALUE, best = Integer.MIN_VALUE;
        for (int j = i; j < Math.min(n, i + k); j++) {
            len++;
            maxEl = Math.max(maxEl, arr[j]);
            best = Math.max(best, len * maxEl + f(j + 1, arr, k, dp));
        }
        return dp[i] = best;
    }
}
