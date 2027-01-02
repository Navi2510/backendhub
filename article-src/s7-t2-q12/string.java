import java.util.*;

class Solution {
    // digit → letters
    private static final String[] MAP = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    private void solve(int i, String digits, String cur, List<String> ans) {
        if (i == digits.length()) {   // base case: har digit ka letter chuna → save
            ans.add(cur);
            return;
        }

        for (char ch : MAP[digits.charAt(i) - '0'].toCharArray()) {   // Step 1: is digit ka har letter
            solve(i + 1, digits, cur + ch, ans);   // Step 2: agla digit (cur + ch nayi string, undo nahi)
        }
    }

    public List<String> letterCombinations(String digits) {
        List<String> ans = new ArrayList<>();
        if (digits.isEmpty()) return ans;   // khaali input → khaali list
        solve(0, digits, "", ans);
        return ans;
    }
}
