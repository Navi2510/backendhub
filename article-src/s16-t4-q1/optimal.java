import java.util.*;

class Solution {
    public boolean isSubsetSum(int[] arr, int sum) {
        int n = arr.length;
        boolean[][] dp = new boolean[n][sum + 1];

        // Step 1: base → target 0 hamesha true, aur arr[0] khud
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (arr[0] <= sum) dp[0][arr[0]] = true;

        // Step 2: row by row bharo
        for (int i = 1; i < n; i++) {
            for (int target = 1; target <= sum; target++) {
                boolean notTake = dp[i - 1][target];
                boolean take = false;
                if (arr[i] <= target) take = dp[i - 1][target - arr[i]];
                dp[i][target] = take || notTake;
            }
        }
        return dp[n - 1][sum];
    }
}
