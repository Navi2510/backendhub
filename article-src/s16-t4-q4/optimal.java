import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int perfectSum(int[] arr, int target) {
        int n = arr.length;
        int[][] dp = new int[n][target + 1];

        // Step 1: base row: index 0
        dp[0][0] = (arr[0] == 0) ? 2 : 1;                         // lo ya mat lo (zero) / mat lo
        if (arr[0] != 0 && arr[0] <= target) dp[0][arr[0]] = 1;   // sirf arr[0] lo

        // Step 2: row by row bharo
        for (int i = 1; i < n; i++) {
            for (int t = 0; t <= target; t++) {
                int notTake = dp[i - 1][t];
                int take = 0;
                if (arr[i] <= t) take = dp[i - 1][t - arr[i]];
                dp[i][t] = (notTake + take) % MOD;
            }
        }
        return dp[n - 1][target];
    }
}
