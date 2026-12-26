class Solution {
public:
    bool isMatch(string s, string p) {
        return f((int)p.size(), (int)s.size(), p, s);
    }

    // f(i, j) = pattern ke pehle i chars, string ke pehle j chars ko match karte?
    bool f(int i, int j, string p, string s) {
        // Step 1: base cases
        if (i == 0 && j == 0) return true;   // dono khatam
        if (i == 0) return false;            // pattern khatam, string baaki
        if (j == 0) {                        // string khatam → bacha pattern sirf '*' ho
            for (int k = 0; k < i; k++)
                if (p[k] != '*') return false;
            return true;
        }

        // Step 2: same char ya '?' → dono aage
        if (p[i - 1] == s[j - 1] || p[i - 1] == '?') return f(i - 1, j - 1, p, s);

        // Step 3: '*' → khaali (pattern aage) ya ek char kha lo (string aage)
        if (p[i - 1] == '*') return f(i - 1, j, p, s) || f(i, j - 1, p, s);
        return false;
    }
};
