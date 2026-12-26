class Solution {
public:
    int minDistance(string word1, string word2) {
        int n = (int)word1.size(), m = (int)word2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, -1));
        return f(n, m, word1, word2, dp);
    }

    int f(int i, int j, string s1, string s2, vector<vector<int>>& dp) {
        if (i == 0) return j;
        if (j == 0) return i;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: same → diagonal; warna 1 + min(3 ops)
        if (s1[i - 1] == s2[j - 1]) return dp[i][j] = f(i - 1, j - 1, s1, s2, dp);
        int ins = f(i, j - 1, s1, s2, dp);
        int del = f(i - 1, j, s1, s2, dp);
        int rep = f(i - 1, j - 1, s1, s2, dp);
        return dp[i][j] = 1 + min(ins, min(del, rep));
    }
};
