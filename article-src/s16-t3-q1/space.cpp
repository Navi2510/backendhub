class Solution {
public:
    int ninjaTraining(vector<vector<int>>& points) {
        int n = points.size();

        // Step 1: sirf pichhla din chahiye → prev[4]
        vector<int> prev(4);
        prev[0] = max(points[0][1], points[0][2]);
        prev[1] = max(points[0][0], points[0][2]);
        prev[2] = max(points[0][0], points[0][1]);
        prev[3] = max({points[0][0], points[0][1], points[0][2]});

        // Step 2: har din temp banao, phir prev = temp
        for (int day = 1; day < n; day++) {
            vector<int> temp(4, 0);
            for (int last = 0; last < 4; last++)
                for (int t = 0; t < 3; t++)
                    if (t != last) temp[last] = max(temp[last], points[day][t] + prev[t]);
            prev = temp;
        }
        return prev[3];
    }
};
