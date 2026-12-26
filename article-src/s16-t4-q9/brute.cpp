class Solution {
public:
    int change(int amount, vector<int>& coins) {
        return (int)f((int)coins.size() - 1, amount, coins);
    }

    // f(i, T) = coins 0..i (unlimited) se T banane ke tareeke
    long long f(int i, int T, vector<int>& coins) {
        // Step 1: base → sirf coin 0: divide ho to 1 tareeka
        if (i == 0) return (T % coins[0] == 0) ? 1 : 0;

        // Step 2: not take + take (same i pe raho)
        long long notTake = f(i - 1, T, coins);
        long long take = 0;
        if (coins[i] <= T) take = f(i, T - coins[i], coins);
        return notTake + take;
    }
};
