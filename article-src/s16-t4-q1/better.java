import java.util.*;

class Solution {
    public boolean isSubsetSum(int[] arr, int sum) {
        int n = arr.length;
        int[][] dp = new int[n][sum + 1];
        for (int[] row : dp) Arrays.fill(row, -1);   // -1 = abhi nahi nikala, 0 = false, 1 = true
        return f(n - 1, sum, arr, dp);
    }

    private boolean f(int i, int target, int[] arr, int[][] dp) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;

        if (dp[i][target] != -1) return dp[i][target] == 1;   // Step 1: pehle se pata

        // Step 2: not pick / pick
        boolean notTake = f(i - 1, target, arr, dp);
        boolean take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);

        // Step 3: store
        dp[i][target] = (take || notTake) ? 1 : 0;
        return take || notTake;
    }
}
