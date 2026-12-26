import java.util.*;

class Solution {
    public int minDistance(String word1, String word2) {
        return f(word1.length(), word2.length(), word1, word2);
    }

    // f(i, j) = s1 ke pehle i chars ko s2 ke pehle j chars banane ke min operations
    private int f(int i, int j, String s1, String s2) {
        // Step 1: ek string khaali
        if (i == 0) return j;   // j chars insert
        if (j == 0) return i;   // i chars delete

        // Step 2: last chars same → kuch nahi karna
        if (s1.charAt(i - 1) == s2.charAt(j - 1)) return f(i - 1, j - 1, s1, s2);

        // Step 3: insert / delete / replace, min + 1
        int ins = f(i, j - 1, s1, s2);
        int del = f(i - 1, j, s1, s2);
        int rep = f(i - 1, j - 1, s1, s2);
        return 1 + Math.min(ins, Math.min(del, rep));
    }
}
