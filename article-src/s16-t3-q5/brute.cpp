class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        return f(0, 0, triangle);
    }

    // f(i, j) = (i, j) se neeche last row tak minimum sum
    int f(int i, int j, vector<vector<int>>& t) {
        // Step 1: last row → sirf apni value
        if (i == (int)t.size() - 1) return t[i][j];

        // Step 2: seedha neeche ya diagonal neeche, sasta wala
        int down = t[i][j] + f(i + 1, j, t);
        int diag = t[i][j] + f(i + 1, j + 1, t);
        return min(down, diag);
    }
};
