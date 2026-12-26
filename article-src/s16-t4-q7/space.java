import java.util.*;

class Solution {
    public int coinChange(int[] coins, int amount) {
        int n = coins.length;
        int[] prev = new int[amount + 1];
        for (int T = 0; T <= amount; T++) prev[T] = (T % coins[0] == 0) ? T / coins[0] : 1000000000;

        // Step 1: cur[T] = min(prev[T], 1 + cur[T - coin])
        for (int i = 1; i < n; i++) {
            int[] cur = new int[amount + 1];
            for (int T = 0; T <= amount; T++) {
                int notTake = prev[T];
                int take = 1000000000;
                if (coins[i] <= T) take = 1 + cur[T - coins[i]];
                cur[T] = Math.min(take, notTake);
            }
            prev = cur;
        }
        int ans = prev[amount];
        return (ans >= 1000000000) ? -1 : ans;
    }
}
