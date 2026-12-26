class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) {
        int n = (int)matrix.size(), m = (int)matrix[0].size(), count = 0;

        // Step 1: har top-left (i, j) se har size try, jab tak sab 1
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                for (int size = 1; i + size <= n && j + size <= m; size++) {
                    bool ok = true;
                    for (int r = i; r < i + size && ok; r++)
                        for (int c = j; c < j + size; c++)
                            if (matrix[r][c] == 0) {
                                ok = false;
                                break;
                            }
                    if (!ok) break;   // bada square bhi nahi banega
                    count++;
                }
            }
        }
        return count;
    }
};
