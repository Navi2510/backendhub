import java.util.*;

class Solution {
    public double myPow(double x, int n) {
        long N = n;   // Step 1: overflow se bachne ke liye long
        if (N < 0) N = -N;

        double ans = solve(x, N);   // Step 2: positive power nikaalo
        return n < 0 ? 1.0 / ans : ans;   // Step 3: negative power = reciprocal
    }

    private double solve(double x, long n) {
        if (n == 0) return 1.0;   // base case: x^0 = 1

        double half = solve(x, n / 2);   // aadhi power, sirf ek baar

        if (n % 2 == 0) return half * half;   // even
        return half * half * x;               // odd, ek x extra
    }
}
