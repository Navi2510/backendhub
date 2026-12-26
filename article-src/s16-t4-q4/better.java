import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int perfectSum(int[] arr, int target) {
        int n = arr.length;
        int[][] dp = new int[n][target + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(n - 1, target, arr, dp);
    }

    private int f(int i, int target, int[] arr, int[][] dp) {
        if (i == 0) {
            if (target == 0 && arr[0] == 0) return 2;
            if (target == 0 || target == arr[0]) return 1;
            return 0;
        }

        if (dp[i][target] != -1) return dp[i][target];   // Step 1: pehle se pata

        // Step 2: not pick + pick, phir store
        int notTake = f(i - 1, target, arr, dp);
        int take = 0;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr, dp);
        return dp[i][target] = (notTake + take) % MOD;
    }
}
