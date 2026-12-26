class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        int n = triangle.size();

        // Step 1: front = neeche wali row
        vector<int> front(n);
        for (int j = 0; j < n; j++) front[j] = triangle[n - 1][j];

        for (int i = n - 2; i >= 0; i--) {
            vector<int> cur(n, 0);
            for (int j = 0; j <= i; j++) cur[j] = triangle[i][j] + min(front[j], front[j + 1]);

            // Step 2: ye row ab upar wali ke liye 'neeche'
            front = cur;
        }
        return front[0];
    }
};
