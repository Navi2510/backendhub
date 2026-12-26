class Solution {
public:
    int longestCommonSubstr(string s1, string s2) {
        int n = (int)s1.size(), m = (int)s2.size(), ans = 0;

        // Step 1: har (i, j) start pair se jitna match ho utna aage badho
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int len = 0;
                while (i + len < n && j + len < m && s1[i + len] == s2[j + len]) len++;
                ans = max(ans, len);
            }
        }
        return ans;
    }
};
