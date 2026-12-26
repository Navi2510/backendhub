import java.util.*;

class Solution {
    public int minimumTotal(List<List<Integer>> triangle) {
        int n = triangle.size();

        // Step 1: front = neeche wali row
        int[] front = new int[n];
        for (int j = 0; j < n; j++) front[j] = triangle.get(n - 1).get(j);

        for (int i = n - 2; i >= 0; i--) {
            int[] cur = new int[n];
            for (int j = 0; j <= i; j++) cur[j] = triangle.get(i).get(j) + Math.min(front[j], front[j + 1]);

            // Step 2: ye row ab upar wali ke liye 'neeche'
            front = cur;
        }
        return front[0];
    }
}
