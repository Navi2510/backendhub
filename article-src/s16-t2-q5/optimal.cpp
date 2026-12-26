class Solution {
public:
    int rob(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];

        // Step 1: first ke bina aur last ke bina → dono ka linear robber, max lo
        return max(linear(nums, 1, n - 1), linear(nums, 0, n - 2));
    }

    // Step 2: House Robber I (space optimized) on a[lo..hi]
    int linear(vector<int>& a, int lo, int hi) {
        int prev = a[lo], prev2 = 0;
        for (int i = lo + 1; i <= hi; i++) {
            int cur = max(a[i] + prev2, prev);
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};
