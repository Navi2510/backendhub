import java.util.*;

class Solution {
    public int uniquePaths(int m, int n) {
        return f(m - 1, n - 1);
    }

    // f(i, j) = (0,0) se (i,j) tak raaste (sirf right / down)
    private int f(int i, int j) {
        // Step 1: base → start cell 1 raasta; grid ke bahar 0
        if (i == 0 && j == 0) return 1;
        if (i < 0 || j < 0) return 0;

        // Step 2: upar se aaye + left se aaye
        int up = f(i - 1, j);
        int left = f(i, j - 1);
        return up + left;
    }
}
