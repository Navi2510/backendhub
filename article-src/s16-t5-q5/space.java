import java.util.*;

class Solution {
    public int minInsertions(String s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        String r = new StringBuilder(s).reverse().toString();
        int n = s.length(), m = r.length();
        int[] prev = new int[m + 1];

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            int[] cur = new int[m + 1];
            for (int j = 1; j <= m; j++) {
                if (s.charAt(i - 1) == r.charAt(j - 1)) cur[j] = 1 + prev[j - 1];
                else cur[j] = Math.max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return s.length() - lcs;
    }
}
