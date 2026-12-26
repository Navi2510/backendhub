class Solution {
public:
    int change(int amount, vector<int>& coins) {
        int n = (int)coins.size();
        vector<unsigned long long> prev(amount + 1, 0);
        for (int T = 0; T <= amount; T++) prev[T] = (T % coins[0] == 0) ? 1 : 0;

        // Step 1: cur[T] = prev[T] + cur[T - coin]
        for (int i = 1; i < n; i++) {
            vector<unsigned long long> cur(amount + 1, 0);
            for (int T = 0; T <= amount; T++) {
                unsigned long long notTake = prev[T];
                unsigned long long take = 0;
                if (coins[i] <= T) take = cur[T - coins[i]];
                cur[T] = notTake + take;
            }
            prev = cur;
        }
        return (int)prev[amount];
    }
};
