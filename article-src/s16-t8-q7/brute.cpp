class Solution {
public:
    int maxSumAfterPartitioning(vector<int>& arr, int k) {
        return f(0, arr, k);
    }

    // f(i) = arr[i..] ka max sum (front partition, har part <= k)
    int f(int i, vector<int>& arr, int k) {
        int n = (int)arr.size();

        if (i == n) return 0;   // Step 1: kuch nahi bacha

        // Step 2: pehla part arr[i..j], length <= k
        int len = 0, maxEl = INT_MIN, best = INT_MIN;
        for (int j = i; j < min(n, i + k); j++) {
            len++;
            maxEl = max(maxEl, arr[j]);
            best = max(best, len * maxEl + f(j + 1, arr, k));
        }
        return best;
    }
};
