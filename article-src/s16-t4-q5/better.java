import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int countPartitions(int[] arr, int d) {
        // Step 1: S1 - S2 = d, S1 + S2 = total → S2 = (total - d) / 2
        int total = 0;
        for (int x : arr) total += x;
        if (total - d < 0 || (total - d) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int target = (total - d) / 2;

        // Step 2: memo count
        int[][] dp = new int[arr.length][target + 1];
        for (int[] row : dp) Arrays.fill(row, -1);
        return f(arr.length - 1, target, arr, dp);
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
