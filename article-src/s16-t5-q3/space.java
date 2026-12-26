import java.util.*;

class Solution {
    public int longestCommonSubstr(String s1, String s2) {
        int n = s1.length(), m = s2.length(), ans = 0;
        int[] prev = new int[m + 1];

        // Step 1: sirf diagonal chahiye → pichhli row kaafi
        for (int i = 1; i <= n; i++) {
            int[] cur = new int[m + 1];
            for (int j = 1; j <= m; j++) {
                if (s1.charAt(i - 1) == s2.charAt(j - 1)) {
                    cur[j] = 1 + prev[j - 1];
                    ans = Math.max(ans, cur[j]);
                }
            }
            prev = cur;
        }
        return ans;
    }
}
