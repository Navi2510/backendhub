import java.util.*;

class Solution {
    public int maxCoins(int[] nums) {
        int n = nums.length;

        int[] a = new int[n + 2];   // Step 0: dono taraf 1 jodo
        a[0] = 1;
        a[n + 1] = 1;
        for (int i = 0; i < n; i++) a[i + 1] = nums[i];
        int[][] dp = new int[n + 2][n + 2];   // i > j → 0

        // Step 1: i peeche se, j aage se
        for (int i = n; i >= 1; i--) {
            for (int j = i; j <= n; j++) {
                int maxi = 0;
                for (int k = i; k <= j; k++) {
                    int coins = a[i - 1] * a[k] * a[j + 1] + dp[i][k - 1] + dp[k + 1][j];
                    maxi = Math.max(maxi, coins);
                }
                dp[i][j] = maxi;
            }
        }
        return dp[1][n];
    }
}
