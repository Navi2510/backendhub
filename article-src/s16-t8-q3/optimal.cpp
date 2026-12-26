class Solution {
public:
    int minCost(int n, vector<int>& cuts) {
        int c = (int)cuts.size();

        sort(cuts.begin(), cuts.end());   // Step 0: sort → cuts independent ho jaate
        vector<int> pos(c + 2, 0);
        pos[0] = 0;   // dono ends add
        pos[c + 1] = n;
        for (int i = 0; i < c; i++) pos[i + 1] = cuts[i];
        vector<vector<int>> dp(c + 2, vector<int>(c + 2, 0));   // i > j → 0

        // Step 1: i peeche se, j aage se
        for (int i = c; i >= 1; i--) {
            for (int j = i; j <= c; j++) {
                int mini = INT_MAX;
                for (int k = i; k <= j; k++) {
                    int cost = pos[j + 1] - pos[i - 1] + dp[i][k - 1] + dp[k + 1][j];
                    mini = min(mini, cost);
                }
                dp[i][j] = mini;
            }
        }
        return dp[1][c];
    }
};
