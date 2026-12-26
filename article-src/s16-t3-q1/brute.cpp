class Solution {
public:
    int ninjaTraining(vector<vector<int>>& points) {
        int n = points.size();
        return f(n - 1, 3, points);   // last = 3 → kal kuch bhi nahi kiya (koi rok nahi)
    }

    // f(day, last) = day 0..day tak max points, jab day+1 pe 'last' task kiya
    int f(int day, int last, vector<vector<int>>& p) {
        // Step 1: base day 0 → last ke alawa sabse bada task
        if (day == 0) {
            int best = 0;
            for (int t = 0; t < 3; t++)
                if (t != last) best = max(best, p[0][t]);
            return best;
        }

        // Step 2: aaj ka har task (last ke alawa) try karo
        int best = 0;
        for (int t = 0; t < 3; t++) {
            if (t == last) continue;
            best = max(best, p[day][t] + f(day - 1, t, p));
        }
        return best;
    }
};
