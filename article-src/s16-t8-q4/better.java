import java.util.*;

class Solution {
    public int maxCoins(int[] nums) {
        int n = nums.length;

        int[] a = new int[n + 2];   // Step 0: dono taraf 1 jodo
        a[0] = 1;
        a[n + 1] = 1;
        for (int i = 0; i < n; i++) a[i + 1] = nums[i];
        int[][] dp = new int[n + 2][n + 2];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(1, n, a, dp);
    }

    private int f(int i, int j, int[] a, int[][] dp) {
        if (i > j) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: har k aakhri, max store
        int maxi = 0;
        for (int k = i; k <= j; k++) {
            int coins = a[i - 1] * a[k] * a[j + 1] + f(i, k - 1, a, dp) + f(k + 1, j, a, dp);
            maxi = Math.max(maxi, coins);
        }
        return dp[i][j] = maxi;
    }
}
