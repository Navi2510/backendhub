class Solution {
public:
    int longestStrChain(vector<string>& words) {
        int n = words.size();
        sort(words.begin(), words.end(), [](const string& a, const string& b) {
            return a.size() < b.size();
        });   // Step 1: length se sort
        vector<int> dp(n, 1);
        int best = 0;

        // Step 2: LIS jaisa, condition: words[prev] + 1 char = words[i]
        for (int i = 0; i < n; i++) {
            for (int prev = 0; prev < i; prev++) {
                if (isPred(words[prev], words[i]) && 1 + dp[prev] > dp[i]) dp[i] = 1 + dp[prev];
            }
            best = max(best, dp[i]);
        }
        return best;
    }

    // a me ek char jodke b banta hai? (two pointers)
    bool isPred(const string& a, const string& b) {
        if (b.size() != a.size() + 1) return false;
        size_t i = 0, j = 0;
        while (j < b.size()) {
            if (i < a.size() && a[i] == b[j]) {
                i++;
                j++;
            } else {
                j++;   // b ka extra char skip
            }
        }
        return i == a.size() && j == b.size();
    }
};
