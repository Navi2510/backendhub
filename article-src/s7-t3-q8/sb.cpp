class Solution {
public:
    void solve(int i, const string& num, int target, string& expr, long long value, long long last, vector<string>& ans) {
        if (i == (int)num.size()) {   // base case: saare digits use → value target? save
            if (value == target) ans.push_back(expr);
            return;
        }

        int len = expr.size();   // undo ke liye purani length yaad rakho

        for (int j = i; j < (int)num.size(); j++) {   // Step 1: agla number num[i..j]
            if (j > i && num[i] == '0') break;        // leading zero wala number nahi
            string part = num.substr(i, j - i + 1);
            long long cur = stoll(part);

            if (i == 0) {   // pehla number: operator nahi
                expr += part;
                solve(j + 1, num, target, expr, cur, cur, ans);
                expr.resize(len);   // undo
            } else {
                // Step 2: + → value + cur, last = cur
                expr += "+" + part;
                solve(j + 1, num, target, expr, value + cur, cur, ans);
                expr.resize(len);   // undo

                // - → last = -cur
                expr += "-" + part;
                solve(j + 1, num, target, expr, value - cur, -cur, ans);
                expr.resize(len);

                // * → pichhla term hatao, last*cur jodo (precedence)
                expr += "*" + part;
                solve(j + 1, num, target, expr, value - last + last * cur, last * cur, ans);
                expr.resize(len);
            }
        }
    }

    vector<string> addOperators(string num, int target) {
        vector<string> ans;
        string expr;
        solve(0, num, target, expr, 0, 0, ans);
        return ans;
    }
};
