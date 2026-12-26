class Solution {
public:
    static const int MOD = 1000000007;

    int countWays(string s) {
        return (int)f(0, (int)s.size() - 1, 1, s);
    }

    // f(i, j, isTrue) = s[i..j] ko kitne tareeke se bracket karein ki result isTrue ho
    long long f(int i, int j, int isTrue, string s) {
        // Step 1: ek hi symbol
        if (i == j) {
            if (isTrue == 1) return s[i] == 'T' ? 1 : 0;
            return s[i] == 'F' ? 1 : 0;
        }

        // Step 2: har operator k (odd index) pe todo
        long long ways = 0;
        for (int k = i + 1; k < j; k += 2) {
            long long lT = f(i, k - 1, 1, s), lF = f(i, k - 1, 0, s);
            long long rT = f(k + 1, j, 1, s), rF = f(k + 1, j, 0, s);
            char op = s[k];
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
};
