import java.util.*;

class Solution {
    private void generate(List<String> result, int n, int open, int close, String str) {
        if (str.length() == 2 * n) {   // base case: 2n length → save
            result.add(str);
            return;
        }

        if (open < n) {   // Step 1: "(" bacha hai → lagao (str + "(" nayi string, undo nahi chahiye)
            generate(result, n, open + 1, close, str + "(");
        }

        if (close < open) {   // Step 2: ")" sirf jab koi "(" khula ho
            generate(result, n, open, close + 1, str + ")");
        }
    }

    public List<String> generateParenthesis(int n) {
        List<String> result = new ArrayList<>();
        generate(result, n, 0, 0, "");   // open 0, close 0, khaali string se shuru
        return result;
    }
}
