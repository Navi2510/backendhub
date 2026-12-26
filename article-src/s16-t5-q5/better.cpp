class Solution {
public:
    int minInsertions(string s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        string r = string(s.rbegin(), s.rend());
        int n = (int)s.size(), m = (int)r.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));
        int lcs = f(n, m, s, r, dp);
        return (int)s.size() - lcs;
    }

    int f(int i, int j, string s1, string s2, vector<vector<int>>& dp) {
        if (i == 0 || j == 0) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: match → diagonal + 1, warna max(upar, left)
        if (s1[i - 1] == s2[j - 1]) return dp[i][j] = 1 + f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = max(f(i - 1, j, s1, s2, dp), f(i, j - 1, s1, s2, dp));
    }
};
