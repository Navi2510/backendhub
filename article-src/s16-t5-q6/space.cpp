class Solution {
public:
    int minDistance(string word1, string word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = (int)word1.size(), m = (int)word2.size();
        vector<int> prev(m + 1, 0);

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            vector<int> cur(m + 1, 0);
            for (int j = 1; j <= m; j++) {
                if (word1[i - 1] == word2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return (int)word1.size() + (int)word2.size() - 2 * lcs;
    }
};
