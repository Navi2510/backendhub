class Solution {
public:
    int minCut(string s) {
        int n = (int)s.size();
        vector<int> dp(n + 1, 0);   // dp[n] = 0

        // Step 1: i peeche se
        for (int i = n - 1; i >= 0; i--) {
            int mini = INT_MAX;
            for (int j = i; j < n; j++) {
                if (isPal(i, j, s)) mini = min(mini, 1 + dp[j + 1]);
            }
            dp[i] = mini;
        }
        return dp[0] - 1;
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
