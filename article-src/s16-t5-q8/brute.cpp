class Solution {
public:
    int numDistinct(string s, string t) {
        return (int)f((int)s.size(), (int)t.size(), s, t);
    }

    // f(i, j) = s ke pehle i chars me t ke pehle j chars kitni baar (subsequence)
    long long f(int i, int j, string s, string t) {
        // Step 1: t khatam → 1 tareeka mil gaya; s khatam (t baaki) → 0
        if (j == 0) return 1;
        if (i == 0) return 0;

        // Step 2: match → use karo ya chhodo; mismatch → s ka char chhodo
        if (s[i - 1] == t[j - 1]) return f(i - 1, j - 1, s, t) + f(i - 1, j, s, t);
        return f(i - 1, j, s, t);
    }
};
