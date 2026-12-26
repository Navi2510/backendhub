import java.util.*;

class Solution {
    public int change(int amount, int[] coins) {
        int n = coins.length;
        long[][] dp = new long[n][amount + 1];

        // Step 1: base row → coin 0 se divide ho to 1
        for (int T = 0; T <= amount; T++) dp[0][T] = (T % coins[0] == 0) ? 1 : 0;

        // Step 2: row by row; take same row se
        for (int i = 1; i < n; i++) {
            for (int T = 0; T <= amount; T++) {
                long notTake = dp[i - 1][T];
                long take = 0;
                if (coins[i] <= T) take = dp[i][T - coins[i]];
                dp[i][T] = notTake + take;
            }
        }
        return (int) dp[n - 1][amount];
    }
}
