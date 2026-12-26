class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int n = (int)text1.size(), m = (int)text2.size();
        int lcs = f(n, m, text1, text2);
        return lcs;
    }

    // f(i, j) = LCS of first i chars of s1 and first j chars of s2 (1-based shift)
    int f(int i, int j, string s1, string s2) {
        // Step 1: koi string khatam → 0
        if (i == 0 || j == 0) return 0;

        // Step 2: last chars match → dono me se hatao, +1
        if (s1[i - 1] == s2[j - 1]) return 1 + f(i - 1, j - 1, s1, s2);

        // Step 3: match nahi → ek-ek karke hatao, max lo
        return max(f(i - 1, j, s1, s2), f(i, j - 1, s1, s2));
    }
};
