class Solution {
public:
    int frogJump(vector<int>& heights) {
        int n = heights.size();
        vector<int> dp(n, -1);
        return f(n - 1, heights, dp);
    }

    int f(int i, vector<int>& h, vector<int>& dp) {
        if (i == 0) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: dono jumps try karo, min store karo
        int one = f(i - 1, h, dp) + abs(h[i] - h[i - 1]);
        int two = INT_MAX;
        if (i > 1) two = f(i - 2, h, dp) + abs(h[i] - h[i - 2]);
        return dp[i] = min(one, two);
    }
};
