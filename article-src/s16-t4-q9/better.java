import java.util.*;

class Solution {
    public int change(int amount, int[] coins) {
        int n = coins.length;
        long[][] dp = new long[n][amount + 1];
        for (long[] row : dp) Arrays.fill(row, -1);
        return (int) f(n - 1, amount, coins, dp);
    }

    private long f(int i, int T, int[] coins, long[][] dp) {
        if (i == 0) return (T % coins[0] == 0) ? 1 : 0;

        if (dp[i][T] != -1) return dp[i][T];   // Step 1: pehle se pata

        // Step 2: not take + take, store
        long notTake = f(i - 1, T, coins, dp);
        long take = 0;
        if (coins[i] <= T) take = f(i, T - coins[i], coins, dp);
        return dp[i][T] = notTake + take;
    }
}
