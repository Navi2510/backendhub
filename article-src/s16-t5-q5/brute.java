import java.util.*;

class Solution {
    public int minInsertions(String s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        String r = new StringBuilder(s).reverse().toString();
        int n = s.length(), m = r.length();
        int lcs = f(n, m, s, r);
        return s.length() - lcs;
    }

    // f(i, j) = LCS of first i chars of s1 and first j chars of s2 (1-based shift)
    private int f(int i, int j, String s1, String s2) {
        // Step 1: koi string khatam → 0
        if (i == 0 || j == 0) return 0;

        // Step 2: last chars match → dono me se hatao, +1
        if (s1.charAt(i - 1) == s2.charAt(j - 1)) return 1 + f(i - 1, j - 1, s1, s2);

        // Step 3: match nahi → ek-ek karke hatao, max lo
        return Math.max(f(i - 1, j, s1, s2), f(i, j - 1, s1, s2));
    }
}
