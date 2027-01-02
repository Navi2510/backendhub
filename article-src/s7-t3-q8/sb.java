import java.util.*;

class Solution {
    private void solve(int i, String num, int target, StringBuilder expr, long value, long last, List<String> ans) {
        if (i == num.length()) {   // base case: saare digits use → value target? save
            if (value == target) ans.add(expr.toString());
            return;
        }

        int len = expr.length();   // undo ke liye purani length yaad rakho

        for (int j = i; j < num.length(); j++) {        // Step 1: agla number num[i..j]
            if (j > i && num.charAt(i) == '0') break;   // leading zero wala number nahi
            String part = num.substring(i, j + 1);
            long cur = Long.parseLong(part);

            if (i == 0) {   // pehla number: operator nahi
                expr.append(part);
                solve(j + 1, num, target, expr, cur, cur, ans);
                expr.setLength(len);   // undo
            } else {
                // Step 2: + → value + cur, last = cur
                expr.append('+').append(part);
                solve(j + 1, num, target, expr, value + cur, cur, ans);
                expr.setLength(len);   // undo

                // - → last = -cur
                expr.append('-').append(part);
                solve(j + 1, num, target, expr, value - cur, -cur, ans);
                expr.setLength(len);

                // * → pichhla term hatao, last*cur jodo (precedence)
                expr.append('*').append(part);
                solve(j + 1, num, target, expr, value - last + last * cur, last * cur, ans);
                expr.setLength(len);
            }
        }
    }

    public List<String> addOperators(String num, int target) {
        List<String> ans = new ArrayList<>();
        solve(0, num, target, new StringBuilder(), 0, 0, ans);
        return ans;
    }
}
