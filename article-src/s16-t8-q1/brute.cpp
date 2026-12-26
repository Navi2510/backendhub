class Solution {
public:
    int matrixMultiplication(vector<int>& arr) {
        int n = (int)arr.size();
        return f(1, n - 1, arr);   // matrices 1..n-1
    }

    // f(i, j) = matrices i..j (matrix k ka size arr[k-1] x arr[k]) multiply karne ki min cost
    int f(int i, int j, vector<int>& arr) {
        // Step 1: ek hi matrix → koi multiplication nahi
        if (i == j) return 0;

        // Step 2: har partition k try → (i..k) * (k+1..j)
        int mini = INT_MAX;
        for (int k = i; k < j; k++) {
            int steps = arr[i - 1] * arr[k] * arr[j] + f(i, k, arr) + f(k + 1, j, arr);
            mini = min(mini, steps);
        }
        return mini;
    }
};
