class Solution {
public:
    bool isSubsetSum(vector<int>& arr, int sum) {
        int n = (int)arr.size();
        return f(n - 1, sum, arr);
    }

    // f(i, target) = arr[0..i] me se koi subset target bana sakta hai?
    bool f(int i, int target, vector<int>& arr) {
        // Step 1: base cases
        if (target == 0) return true;          // khaali subset → sum 0
        if (i == 0) return arr[0] == target;   // sirf ek element bacha

        // Step 2: not pick / pick
        bool notTake = f(i - 1, target, arr);
        bool take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr);

        return take || notTake;
    }
};
