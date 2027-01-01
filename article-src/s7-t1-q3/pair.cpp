class Solution {
public:
    const long long MOD = 1000000007LL;

    long long power(long long x, long long n) {
        long long ans = 1;
        x %= MOD;
        while (n > 0) {
            if (n % 2 == 1) {
                ans = ans * x % MOD;
                n = n - 1;
            } else {
                x = x * x % MOD;
                n = n / 2;
            }
        }
        return ans;
    }

    int countGoodNumbers(long long n) {
        // Step 1: (even, odd) ka har pair = 5 × 4 = 20 choices
        long long ans = power(20, n / 2);

        // Step 2: n odd → aakhri akela even index bacha → ×5
        if (n % 2 == 1) ans = ans * 5 % MOD;

        return (int)ans;
    }
};
