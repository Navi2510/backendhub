import java.util.*;

class Solution {
    public int minimumTotal(List<List<Integer>> triangle) {
        return f(0, 0, triangle);
    }

    // f(i, j) = (i, j) se neeche last row tak minimum sum
    private int f(int i, int j, List<List<Integer>> t) {
        // Step 1: last row → sirf apni value
        if (i == t.size() - 1) return t.get(i).get(j);

        // Step 2: seedha neeche ya diagonal neeche, sasta wala
        int down = t.get(i).get(j) + f(i + 1, j, t);
        int diag = t.get(i).get(j) + f(i + 1, j + 1, t);
        return Math.min(down, diag);
    }
}
