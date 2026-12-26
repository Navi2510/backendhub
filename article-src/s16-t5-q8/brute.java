import java.util.*;

class Solution {
    public int numDistinct(String s, String t) {
        return (int) f(s.length(), t.length(), s, t);
    }

    // f(i, j) = s ke pehle i chars me t ke pehle j chars kitni baar (subsequence)
    private long f(int i, int j, String s, String t) {
        // Step 1: t khatam → 1 tareeka mil gaya; s khatam (t baaki) → 0
        if (j == 0) return 1;
        if (i == 0) return 0;

        // Step 2: match → use karo ya chhodo; mismatch → s ka char chhodo
        if (s.charAt(i - 1) == t.charAt(j - 1)) return f(i - 1, j - 1, s, t) + f(i - 1, j, s, t);
        return f(i - 1, j, s, t);
    }
}
