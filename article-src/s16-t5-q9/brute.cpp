class Solution {
public:
    int minDistance(string word1, string word2) {
        return f((int)word1.size(), (int)word2.size(), word1, word2);
    }

    // f(i, j) = s1 ke pehle i chars ko s2 ke pehle j chars banane ke min operations
    int f(int i, int j, string s1, string s2) {
        // Step 1: ek string khaali
        if (i == 0) return j;   // j chars insert
        if (j == 0) return i;   // i chars delete

        // Step 2: last chars same → kuch nahi karna
        if (s1[i - 1] == s2[j - 1]) return f(i - 1, j - 1, s1, s2);

        // Step 3: insert / delete / replace, min + 1
        int ins = f(i, j - 1, s1, s2);
        int del = f(i - 1, j, s1, s2);
        int rep = f(i - 1, j - 1, s1, s2);
        return 1 + min(ins, min(del, rep));
    }
};
