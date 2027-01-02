class Solution {
public:
    void solve(int n, string cur, vector<string>& ans) {
        if ((int)cur.size() == n) {   // base case: string poori → save
            ans.push_back(cur);
            return;
        }

        solve(n, cur + "0", ans);   // Step 1: 0 hamesha lag sakta (nayi string, undo nahi)

        // Step 2: 1 sirf shuru me ya 0 ke baad
        if (cur.empty() || cur.back() == '0') {
            solve(n, cur + "1", ans);
        }
    }

    vector<string> generateBinaryStrings(int n) {
        vector<string> ans;
        solve(n, "", ans);
        return ans;
    }
};
