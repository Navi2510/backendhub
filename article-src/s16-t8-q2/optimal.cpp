class Solution {
public:
    int matrixMultiplication(vector<int>& arr) {
        int n = (int)arr.size();
        vector<vector<int>> dp(n, vector<int>(n, 0));   // dp[i][i] = 0 (base)

        // Step 1: i peeche se (n-1 → 1), j aage (i+1 → n-1) → chhote ranges pehle bante
        for (int i = n - 1; i >= 1; i--) {
            for (int j = i + 1; j < n; j++) {
                int mini = INT_MAX;
                for (int k = i; k < j; k++) {
                    int steps = arr[i - 1] * arr[k] * arr[j] + dp[i][k] + dp[k + 1][j];
                    mini = min(mini, steps);
                }
                dp[i][j] = mini;
            }
        }
        return dp[1][n - 1];
    }
};
