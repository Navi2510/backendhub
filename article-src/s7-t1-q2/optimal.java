import java.util.*;

class Solution {
    public double myPow(double x, int n) {
        long N = n;   // long: -2^31 ko int me negate nahi kar sakte
        if (N < 0) N = -N;   // Step 1: power positive karo (sign end me)

        double ans = 1.0;

        // Step 2: N ko 0 tak todte jao
        while (N > 0) {
            if (N % 2 == 1) {   // odd: ek x ans me daalo
                ans = ans * x;
                N = N - 1;
            } else {            // even: x square, N aadha
                x = x * x;
                N = N / 2;
            }
        }

        // Step 3: negative power → 1 / ans
        return n < 0 ? 1.0 / ans : ans;
    }
}
