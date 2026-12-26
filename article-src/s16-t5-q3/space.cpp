class Solution {
public:
    int longestCommonSubstr(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size(), ans = 0;
        vector<int> prev(m + 1, 0);

        // Step 1: sirf diagonal chahiye → pichhli row kaafi
        for (int i = 1; i <= n; i++) {
            vector<int> cur(m + 1, 0);
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) {
                    cur[j] = 1 + prev[j - 1];
                    ans = max(ans, cur[j]);
                }
            }
            prev = cur;
        }
        return ans;
    }
};
