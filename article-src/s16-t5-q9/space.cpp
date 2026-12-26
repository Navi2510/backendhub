class Solution {
public:
    int minDistance(string word1, string word2) {
        int n = (int)word1.size(), m = (int)word2.size();
        vector<int> prev(m + 1, 0);
        for (int j = 0; j <= m; j++) prev[j] = j;

        // Step 1: har row sirf pichhli row se; cur[0] = i
        for (int i = 1; i <= n; i++) {
            vector<int> cur(m + 1, 0);
            cur[0] = i;
            for (int j = 1; j <= m; j++) {
                if (word1[i - 1] == word2[j - 1]) cur[j] = prev[j - 1];
                else cur[j] = 1 + min(cur[j - 1], min(prev[j], prev[j - 1]));
            }
            prev = cur;
        }
        return prev[m];
    }
};
