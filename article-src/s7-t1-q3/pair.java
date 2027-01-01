import java.util.*;

class Solution {
    static final long MOD = 1_000_000_007L;

    private long power(long x, long n) {
        long ans = 1;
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

    public int countGoodNumbers(long n) {
        // Step 1: (even, odd) ka har pair = 5 × 4 = 20 choices
        long ans = power(20, n / 2);

        // Step 2: n odd → aakhri akela even index bacha → ×5
        if (n % 2 == 1) ans = ans * 5 % MOD;

        return (int) ans;
    }
}
