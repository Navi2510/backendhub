import java.util.*;

class Solution {
    public int ninjaTraining(int[][] points) {
        int n = points.length;
        return f(n - 1, 3, points);   // last = 3 → kal kuch bhi nahi kiya (koi rok nahi)
    }

    // f(day, last) = day 0..day tak max points, jab day+1 pe 'last' task kiya
    private int f(int day, int last, int[][] p) {
        // Step 1: base day 0 → last ke alawa sabse bada task
        if (day == 0) {
            int best = 0;
            for (int t = 0; t < 3; t++)
                if (t != last) best = Math.max(best, p[0][t]);
            return best;
        }

        // Step 2: aaj ka har task (last ke alawa) try karo
        int best = 0;
        for (int t = 0; t < 3; t++) {
            if (t == last) continue;
            best = Math.max(best, p[day][t] + f(day - 1, t, p));
        }
        return best;
    }
}
