class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int n = (int)text1.size(), m = (int)text2.size();
        vector<int> prev(m + 1, 0);

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            vector<int> cur(m + 1, 0);
            for (int j = 1; j <= m; j++) {
                if (text1[i - 1] == text2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return lcs;
    }
};
