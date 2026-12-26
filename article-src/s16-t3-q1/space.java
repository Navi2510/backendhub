import java.util.*;

class Solution {
    public int ninjaTraining(int[][] points) {
        int n = points.length;

        // Step 1: sirf pichhla din chahiye → prev[4]
        int[] prev = new int[4];
        prev[0] = Math.max(points[0][1], points[0][2]);
        prev[1] = Math.max(points[0][0], points[0][2]);
        prev[2] = Math.max(points[0][0], points[0][1]);
        prev[3] = Math.max(points[0][0], Math.max(points[0][1], points[0][2]));

        // Step 2: har din temp banao, phir prev = temp
        for (int day = 1; day < n; day++) {
            int[] temp = new int[4];
            for (int last = 0; last < 4; last++)
                for (int t = 0; t < 3; t++)
                    if (t != last) temp[last] = Math.max(temp[last], points[day][t] + prev[t]);
            prev = temp;
        }
        return prev[3];
    }
}
