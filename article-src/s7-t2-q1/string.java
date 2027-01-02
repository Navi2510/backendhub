import java.util.*;

class Solution {
    private void solve(int n, String cur, List<String> ans) {
        if (cur.length() == n) {   // base case: string poori → save
            ans.add(cur);
            return;
        }

        solve(n, cur + "0", ans);   // Step 1: 0 hamesha lag sakta (nayi string, undo nahi)

        // Step 2: 1 sirf shuru me ya 0 ke baad
        if (cur.length() == 0 || cur.charAt(cur.length() - 1) == '0') {
            solve(n, cur + "1", ans);
        }
    }

    public List<String> generateBinaryStrings(int n) {
        List<String> ans = new ArrayList<>();
        solve(n, "", ans);
        return ans;
    }
}
