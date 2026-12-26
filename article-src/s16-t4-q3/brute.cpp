class Solution {
public:
    int minDifference(vector<int>& arr) {
        int n = (int)arr.size(), total = 0;
        for (int x : arr) total += x;

        // Step 1: har possible s1 (0..total) check → kya ye subset sum ban sakta hai?
        int mini = INT_MAX;
        for (int s1 = 0; s1 <= total; s1++) {
            if (f(n - 1, s1, arr)) {
                int s2 = total - s1;   // baaki sab doosre group me
                mini = min(mini, abs(s1 - s2));
            }
        }
        return mini;
    }

    bool f(int i, int target, vector<int>& arr) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        bool notTake = f(i - 1, target, arr);
        bool take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr);
        return take || notTake;
    }
};
