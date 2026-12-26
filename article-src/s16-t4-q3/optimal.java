import java.util.*;

class Solution {
    public int minDifference(int[] arr) {
        int n = arr.length, total = 0;
        for (int x : arr) total += x;

        // Step 1: subset-sum table target = total tak
        boolean[][] dp = new boolean[n][total + 1];
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (arr[0] <= total) dp[0][arr[0]] = true;
        for (int i = 1; i < n; i++) {
            for (int t = 1; t <= total; t++) {
                boolean notTake = dp[i - 1][t];
                boolean take = false;
                if (arr[i] <= t) take = dp[i - 1][t - arr[i]];
                dp[i][t] = take || notTake;
            }
        }

        // Step 2: last row me har true s1 → |total - 2·s1| ka min
        int mini = Integer.MAX_VALUE;
        for (int s1 = 0; s1 <= total; s1++) {
            if (dp[n - 1][s1]) mini = Math.min(mini, Math.abs(total - 2 * s1));
        }
        return mini;
    }
}
