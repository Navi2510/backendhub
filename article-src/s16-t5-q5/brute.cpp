class Solution {
public:
    int minInsertions(string s) {
        // Step 0: jo LPS me nahi hai, unhe insert karna padega → n - LPS
        string r = string(s.rbegin(), s.rend());
        int n = (int)s.size(), m = (int)r.size();
        int lcs = f(n, m, s, r);
        return (int)s.size() - lcs;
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
