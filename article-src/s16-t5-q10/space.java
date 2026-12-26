import java.util.*;

class Solution {
    public boolean isMatch(String s, String p) {
        int n = p.length(), m = s.length();
        boolean[] prev = new boolean[m + 1];
        prev[0] = true;

        // Step 1: har row (pattern char) sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            boolean[] cur = new boolean[m + 1];
            cur[0] = prev[0] && p.charAt(i - 1) == '*';
            for (int j = 1; j <= m; j++) {
                if (p.charAt(i - 1) == s.charAt(j - 1) || p.charAt(i - 1) == '?') cur[j] = prev[j - 1];
                else if (p.charAt(i - 1) == '*') cur[j] = prev[j] || cur[j - 1];
                else cur[j] = false;
            }
            prev = cur;
        }
        return prev[m];
    }
}
