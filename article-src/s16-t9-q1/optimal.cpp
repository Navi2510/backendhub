class Solution {
public:
    int maximalRectangle(vector<vector<char>>& matrix) {
        int n = (int)matrix.size(), m = (int)matrix[0].size(), best = 0;
        vector<int> height(m, 0);

        // Step 1: har row ko base maan ke histogram banao
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (matrix[i][j] == '1') height[j]++;
                else height[j] = 0;
            }

            // Step 2: histogram ka largest rectangle (monotonic stack)
            best = max(best, largestHistogram(height));
        }
        return best;
    }

    int largestHistogram(vector<int>& h) {
        int m = (int)h.size(), best = 0;
        vector<int> st(m + 1, 0);   // stack of indices
        int top = -1;
        for (int i = 0; i <= m; i++) {
            int cur = (i == m) ? 0 : h[i];   // end pe 0 → sab pop
            while (top >= 0 && h[st[top]] >= cur) {
                int height = h[st[top]];
                top--;
                int left = (top >= 0) ? st[top] : -1;   // previous smaller
                best = max(best, height * (i - left - 1));
            }
            top++;
            st[top] = i;
        }
        return best;
    }
};
