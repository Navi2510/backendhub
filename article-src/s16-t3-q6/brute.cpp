class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size(), best = INT_MAX;

        // Step 1: last row ka har cell ending point ho sakta hai
        for (int j = 0; j < m; j++) best = min(best, f(n - 1, j, matrix));
        return best;
    }

    // f(i, j) = row 0 se (i, j) tak min falling sum
    int f(int i, int j, vector<vector<int>>& a) {
        // Step 2: bahar → bahut bada; row 0 → apni value
        if (j < 0 || j >= (int)a[0].size()) return 1e9;
        if (i == 0) return a[0][j];

        // Step 3: upar se teen jagah se aa sakte: up-left, up, up-right
        int up = f(i - 1, j, a), ul = f(i - 1, j - 1, a), ur = f(i - 1, j + 1, a);
        return a[i][j] + min({up, ul, ur});
    }
};
