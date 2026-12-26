import java.util.*;

class Solution {
    public int change(int amount, int[] coins) {
        int n = coins.length;
        long[] prev = new long[amount + 1];
        for (int T = 0; T <= amount; T++) prev[T] = (T % coins[0] == 0) ? 1 : 0;

        // Step 1: cur[T] = prev[T] + cur[T - coin]
        for (int i = 1; i < n; i++) {
            long[] cur = new long[amount + 1];
            for (int T = 0; T <= amount; T++) {
                long notTake = prev[T];
                long take = 0;
                if (coins[i] <= T) take = cur[T - coins[i]];
                cur[T] = notTake + take;
            }
            prev = cur;
        }
        return (int) prev[amount];
    }
}
