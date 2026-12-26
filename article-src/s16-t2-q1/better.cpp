class Solution {
public:
    int climbStairs(int n) {
        vector<int> dp(n + 1, -1);
        return f(n, dp);
    }

    int f(int n, vector<int>& dp) {
        if (n <= 1) return 1;

        // Step 1: pehle se nikala hai → wahi do
        if (dp[n] != -1) return dp[n];

        // Step 2: nikaalo aur store karo
        return dp[n] = f(n - 1, dp) + f(n - 2, dp);
    }
};
