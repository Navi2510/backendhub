class Solution {
public:
    void generate(vector<string>& result, int n, int open, int close, string str) {
        if ((int)str.size() == 2 * n) {   // base case: 2n length → save
            result.push_back(str);
            return;
        }

        if (open < n) {   // Step 1: "(" bacha hai → lagao (str by value, undo nahi chahiye)
            generate(result, n, open + 1, close, str + "(");
        }

        if (close < open) {   // Step 2: ")" sirf jab koi "(" khula ho
            generate(result, n, open, close + 1, str + ")");
        }
    }

    vector<string> generateParenthesis(int n) {
        vector<string> result;
        generate(result, n, 0, 0, "");   // open 0, close 0, khaali string se shuru
        return result;
    }
};
