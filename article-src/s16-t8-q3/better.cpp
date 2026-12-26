class Solution {
public:
    int minCost(int n, vector<int>& cuts) {
        int c = (int)cuts.size();

        sort(cuts.begin(), cuts.end());   // Step 0: sort → cuts independent ho jaate
        vector<int> pos(c + 2, 0);
        pos[0] = 0;   // dono ends add
        pos[c + 1] = n;
        for (int i = 0; i < c; i++) pos[i + 1] = cuts[i];
        vector<vector<int>> dp(c + 2, vector<int>(c + 2, -1));
        return f(1, c, pos, dp);
    }

    int f(int i, int j, vector<int>& pos, vector<vector<int>>& dp) {
        if (i > j) return 0;

        if (dp[i][j] != -1) return dp[i][j];   // Step 1: pehle se pata

        // Step 2: har cut pehla, min store
        int mini = INT_MAX;
        for (int k = i; k <= j; k++) {
            int cost = pos[j + 1] - pos[i - 1] + f(i, k - 1, pos, dp) + f(k + 1, j, pos, dp);
            mini = min(mini, cost);
        }
        return dp[i][j] = mini;
    }
};
