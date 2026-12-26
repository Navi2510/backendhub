class Solution {
public:
    int numDistinct(string s, string t) {
        int n = (int)s.size(), m = (int)t.size();
        vector<vector<long long>> dp(n + 1, vector<long long>(m + 1, -1));
        return (int)f(n, m, s, t, dp);
    }

    long long f(int i, int j, string s, string t, vector<vector<long long>>& dp) {
        if (j == 0) return 1;
        if (i == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → use + skip; warna skip
        if (s[i - 1] == t[j - 1]) return dp[i][j] = f(i - 1, j - 1, s, t, dp) + f(i - 1, j, s, t, dp);
        return dp[i][j] = f(i - 1, j, s, t, dp);
    }
};
