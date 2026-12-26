import java.util.*;

class Solution {
    public int longestCommonSubstr(String s1, String s2) {
        int n = s1.length(), m = s2.length(), ans = 0;

        // Step 1: har (i, j) start pair se jitna match ho utna aage badho
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                int len = 0;
                while (i + len < n && j + len < m && s1.charAt(i + len) == s2.charAt(j + len)) len++;
                ans = Math.max(ans, len);
            }
        }
        return ans;
    }
}
