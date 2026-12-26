class Solution {
public:
    int frogJumpK(vector<int>& heights, int k) {
        return f(heights.size() - 1, heights, k);
    }

    int f(int i, vector<int>& h, int k) {
        // Step 1: base → stair 0
        if (i == 0) return 0;

        // Step 2: pichhli k stairs me se har ek se jump try karo
        int best = INT_MAX;
        for (int j = 1; j <= k; j++) {
            if (i - j < 0) break;
            best = min(best, f(i - j, h, k) + abs(h[i] - h[i - j]));
        }
        return best;
    }
};
