import java.util.*;

class Solution {
    public int minDifference(int[] arr) {
        int n = arr.length, total = 0;
        for (int x : arr) total += x;
        int[][] dp = new int[n][total + 1];
        for (int[] row : dp) Arrays.fill(row, -1);   // ek hi dp saare s1 ke liye share

        // Step 1: har s1 check, memo se fast
        int mini = Integer.MAX_VALUE;
        for (int s1 = 0; s1 <= total; s1++) {
            if (f(n - 1, s1, arr, dp)) mini = Math.min(mini, Math.abs(total - 2 * s1));
        }
        return mini;
    }

    private boolean f(int i, int target, int[] arr, int[][] dp) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        if (dp[i][target] != -1) return dp[i][target] == 1;
        boolean notTake = f(i - 1, target, arr, dp);
        boolean take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        dp[i][target] = (take || notTake) ? 1 : 0;
        return take || notTake;
    }
}
