class Solution {
public:
    int minDistance(string word1, string word2) {
        // Step 0: LCS rakho, baaki dono se delete → n + m - 2·LCS
        int n = (int)word1.size(), m = (int)word2.size();
        int lcs = f(n, m, word1, word2);
        return (int)word1.size() + (int)word2.size() - 2 * lcs;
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
