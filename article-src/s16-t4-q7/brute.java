import java.util.*;

class Solution {
    public int coinChange(int[] coins, int amount) {
        int ans = f(coins.length - 1, amount, coins);
        return (ans >= 1000000000) ? -1 : ans;   // 1e9 = impossible
    }

    // f(i, T) = coins 0..i (har coin unlimited) se T banane ke min coins
    private int f(int i, int T, int[] coins) {
        // Step 1: base → sirf coin 0: divide ho to T / coin
        if (i == 0) return (T % coins[0] == 0) ? T / coins[0] : 1000000000;

        // Step 2: not take (aage badho) / take (wahi index pe raho, unlimited)
        int notTake = f(i - 1, T, coins);
        int take = 1000000000;
        if (coins[i] <= T) take = 1 + f(i, T - coins[i], coins);
        return Math.min(take, notTake);
    }
}
