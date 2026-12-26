class Solution {
public:
    static const int MOD = 1000000007;

    int countWays(string s) {
        int n = (int)s.size();
        vector<vector<vector<long long>>> dp(n, vector<vector<long long>>(n, vector<long long>(2, 0)));

        // Step 1: i peeche se, j = i se aage (sirf symbols pe: even index)
        for (int i = n - 1; i >= 0; i -= 2) {
            for (int j = i; j < n; j += 2) {
                for (int isTrue = 0; isTrue <= 1; isTrue++) {
                    if (i == j) {
                        if (isTrue == 1) dp[i][j][isTrue] = s[i] == 'T' ? 1 : 0;
                        else dp[i][j][isTrue] = s[i] == 'F' ? 1 : 0;
                        continue;
                    }

                    // Step 2: har operator k (odd index) pe todo
                    long long ways = 0;
                    for (int k = i + 1; k < j; k += 2) {
                        long long lT = dp[i][k - 1][1], lF = dp[i][k - 1][0];
                        long long rT = dp[k + 1][j][1], rF = dp[k + 1][j][0];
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
                    dp[i][j][isTrue] = ways;
                }
            }
        }
        return (int)dp[0][n - 1][1];
    }
};
