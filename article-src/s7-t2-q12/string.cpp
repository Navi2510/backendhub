class Solution {
public:
    // digit → letters
    vector<string> MAP = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    void solve(int i, const string& digits, string cur, vector<string>& ans) {
        if (i == (int)digits.size()) {   // base case: har digit ka letter chuna → save
            ans.push_back(cur);
            return;
        }

        for (char ch : MAP[digits[i] - '0']) {   // Step 1: is digit ka har letter
            solve(i + 1, digits, cur + ch, ans);   // Step 2: agla digit (cur by value, undo nahi)
        }
    }

    vector<string> letterCombinations(string digits) {
        vector<string> ans;
        if (digits.empty()) return ans;   // khaali input → khaali list
        solve(0, digits, "", ans);
        return ans;
    }
};
