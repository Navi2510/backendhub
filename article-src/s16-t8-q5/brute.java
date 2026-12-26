import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int countWays(String s) {
        return (int) f(0, s.length() - 1, 1, s);
    }

    // f(i, j, isTrue) = s[i..j] ko kitne tareeke se bracket karein ki result isTrue ho
    private long f(int i, int j, int isTrue, String s) {
        // Step 1: ek hi symbol
        if (i == j) {
            if (isTrue == 1) return s.charAt(i) == 'T' ? 1 : 0;
            return s.charAt(i) == 'F' ? 1 : 0;
        }

        // Step 2: har operator k (odd index) pe todo
        long ways = 0;
        for (int k = i + 1; k < j; k += 2) {
            long lT = f(i, k - 1, 1, s), lF = f(i, k - 1, 0, s);
            long rT = f(k + 1, j, 1, s), rF = f(k + 1, j, 0, s);
            char op = s.charAt(k);
            if (op == '&') {
                if (isTrue == 1) ways += lT * rT;
                else ways += lT * rF + lF * rT + lF * rF;
            } else if (op == '|') {
                if (isTrue == 1) ways += lT * rT + lT * rF + lF * rT;
                else ways += lF * rF;
            } else {   // '^'
                if (isTrue == 1) ways += lT * rF + lF * rT;
                else ways += lT * rT + lF * rF;
            }
            ways %= MOD;
        }
        return ways;
    }
}
