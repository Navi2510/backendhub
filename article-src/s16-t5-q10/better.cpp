class Solution {
public:
    bool isMatch(string s, string p) {
        int n = (int)p.size(), m = (int)s.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));
        return f(n, m, p, s, dp);
    }

    bool f(int i, int j, string p, string s, vector<vector<int>>& dp) {
        if (i == 0 && j == 0) return true;
        if (i == 0) return false;
        if (j == 0) {
            for (int k = 0; k < i; k++)
                if (p[k] != '*') return false;
            return true;
        }

        if (dp[i][j] != -1) return dp[i][j] == 1;   // Step 1: pehle se pata

        // Step 2: match / '?' / '*'
        bool res;
        if (p[i - 1] == s[j - 1] || p[i - 1] == '?') res = f(i - 1, j - 1, p, s, dp);
        else if (p[i - 1] == '*') res = f(i - 1, j, p, s, dp) || f(i, j - 1, p, s, dp);
        else res = false;
        dp[i][j] = res ? 1 : 0;
        return res;
    }
};
