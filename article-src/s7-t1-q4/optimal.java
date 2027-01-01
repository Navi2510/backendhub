import java.util.*;

class Solution {
    public void sortStack(Stack<Integer> st) {
        if (st.isEmpty()) return;   // Step 1: base case: khaali stack already sorted

        int x = st.pop();   // Step 2: top nikaalo
        sortStack(st);      // Step 3: baaki stack sort karo
        insert(st, x);      // Step 4: x ko sahi jagah daalo
    }

    private void insert(Stack<Integer> st, int x) {
        // jagah mil gayi: stack khaali ya top <= x
        if (st.isEmpty() || st.peek() <= x) {
            st.push(x);
            return;
        }

        int top = st.pop();   // bada element side me rakho
        insert(st, x);        // neeche insert karo
        st.push(top);         // bada element wapas upar
    }
}
