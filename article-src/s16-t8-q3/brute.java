import java.util.*;

class Solution {
    public int minCost(int n, int[] cuts) {
        int c = cuts.length;

        Arrays.sort(cuts);   // Step 0: sort → cuts independent ho jaate
        int[] pos = new int[c + 2];
        pos[0] = 0;   // dono ends add
        pos[c + 1] = n;
        for (int i = 0; i < c; i++) pos[i + 1] = cuts[i];
        return f(1, c, pos);
    }

    // f(i, j) = cuts i..j lagane ki min cost (stick pos[i-1] se pos[j+1] tak)
    private int f(int i, int j, int[] pos) {
        // Step 1: koi cut nahi
        if (i > j) return 0;

        // Step 2: pehla cut k → cost = stick length + dono taraf
        int mini = Integer.MAX_VALUE;
        for (int k = i; k <= j; k++) {
            int cost = pos[j + 1] - pos[i - 1] + f(i, k - 1, pos) + f(k + 1, j, pos);
            mini = Math.min(mini, cost);
        }
        return mini;
    }
}
