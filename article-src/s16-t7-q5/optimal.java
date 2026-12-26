import java.util.*;

class Solution {
    public int longestStrChain(String[] words) {
        int n = words.length;

        Arrays.sort(words, (a, b) -> a.length() - b.length());   // Step 1: length se sort
        int[] dp = new int[n];
        int best = 0;

        // Step 2: LIS jaisa, condition: words[prev] + 1 char = words[i]
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            for (int prev = 0; prev < i; prev++) {
                if (isPred(words[prev], words[i]) && 1 + dp[prev] > dp[i]) dp[i] = 1 + dp[prev];
            }
            best = Math.max(best, dp[i]);
        }
        return best;
    }

    // a me ek char jodke b banta hai? (two pointers)
    private boolean isPred(String a, String b) {
        if (b.length() != a.length() + 1) return false;
        int i = 0, j = 0;
        while (j < b.length()) {
            if (i < a.length() && a.charAt(i) == b.charAt(j)) {
                i++;
                j++;
            } else {
                j++;   // b ka extra char skip
            }
        }
        return i == a.length() && j == b.length();
    }
}
