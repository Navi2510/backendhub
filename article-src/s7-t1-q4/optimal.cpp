class Solution {
public:
    void sortStack(stack<int>& st) {
        if (st.empty()) return;   // Step 1: base case: khaali stack already sorted

        int x = st.top();   // Step 2: top nikaalo
        st.pop();
        sortStack(st);      // Step 3: baaki stack sort karo
        insert(st, x);      // Step 4: x ko sahi jagah daalo
    }

    void insert(stack<int>& st, int x) {
        // jagah mil gayi: stack khaali ya top <= x
        if (st.empty() || st.top() <= x) {
            st.push(x);
            return;
        }

        int top = st.top();   // bada element side me rakho
        st.pop();
        insert(st, x);        // neeche insert karo
        st.push(top);         // bada element wapas upar
    }
};
