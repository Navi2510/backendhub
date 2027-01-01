import java.util.*;

class Solution {
    static final long MOD = 1_000_000_007L;

    // iterative fast power: odd → ek x ans me, even → x square, n aadha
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
        long even = (n + 1) / 2;   // Step 1: even indices (0,2,..) = (n+1)/2
        long odd = n / 2;          // odd indices = n/2

        return (int) (power(5, even) * power(4, odd) % MOD);   // Step 2: 5^even × 4^odd
    }
}
