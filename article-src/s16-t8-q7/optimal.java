import java.util.*;

class Solution {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.length;
        int[] dp = new int[n + 1];   // dp[n] = 0

        // Step 1: i peeche se
        for (int i = n - 1; i >= 0; i--) {
            int len = 0, maxEl = Integer.MIN_VALUE, best = Integer.MIN_VALUE;
            for (int j = i; j < Math.min(n, i + k); j++) {
                len++;
                maxEl = Math.max(maxEl, arr[j]);
                best = Math.max(best, len * maxEl + dp[j + 1]);
            }
            dp[i] = best;
        }
        return dp[0];
    }
}
