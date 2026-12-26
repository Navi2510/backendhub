class Solution {
public:
    int minCut(string s) {
        int n = (int)s.size();
        vector<int> dp(n, -1);
        return f(0, s, dp) - 1;
    }

    int f(int i, string s, vector<int>& dp) {
        if (i == (int)s.size()) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: pehla palindrome try, min store
        int mini = INT_MAX;
        for (int j = i; j < (int)s.size(); j++) {
            if (isPal(i, j, s)) mini = min(mini, 1 + f(j + 1, s, dp));
        }
        return dp[i] = mini;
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
