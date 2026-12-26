class Solution {
public:
    int minInsertions(string s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        string r = string(s.rbegin(), s.rend());
        int n = (int)s.size(), m = (int)r.size();
        vector<int> prev(m + 1, 0);

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            vector<int> cur(m + 1, 0);
            for (int j = 1; j <= m; j++) {
                if (s[i - 1] == r[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return (int)s.size() - lcs;
    }
};
