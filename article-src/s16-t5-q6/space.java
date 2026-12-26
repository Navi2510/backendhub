import java.util.*;

class Solution {
    public int minDistance(String word1, String word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = word1.length(), m = word2.length();
        int[] prev = new int[m + 1];

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i <= n; i++) {
            int[] cur = new int[m + 1];
            for (int j = 1; j <= m; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) cur[j] = 1 + prev[j - 1];
                else cur[j] = Math.max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return word1.length() + word2.length() - 2 * lcs;
    }
}
