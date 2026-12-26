class Solution {
public:
    int minCut(string s) {
        return f(0, s) - 1;   // f partitions ginta, cuts = partitions - 1
    }

    // f(i) = s[i..] ko palindromes me todne ke min partitions (front partition)
    int f(int i, string s) {
        if (i == (int)s.size()) return 0;   // Step 1: kuch nahi bacha

        // Step 2: pehla palindrome s[i..j], baaki f(j + 1)
        int mini = INT_MAX;
        for (int j = i; j < (int)s.size(); j++) {
            if (isPal(i, j, s)) mini = min(mini, 1 + f(j + 1, s));
        }
        return mini;
    }

    bool isPal(int i, int j, string s) {
        while (i < j) {
            if (s[i] != s[j]) return false;
            i++;
            j--;
        }
        return true;
    }
};
