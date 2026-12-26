from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

M = ["10100", "10111", "11111", "10010"]; n, m = 4, 5
def hist(h):
    best = 0; st = []
    for i in range(m + 1):
        cur = 0 if i == m else h[i]
        while st and h[st[-1]] >= cur:
            ht = h[st.pop()]; left = st[-1] if st else -1; best = max(best, ht * (i - left - 1))
        st.append(i)
    return best
s2 = []; h = [0] * m; best = 0
for i in range(n):
    h = [h[j] + 1 if M[i][j] == "1" else 0 for j in range(m)]
    b = hist(h); best = max(best, b)
    s2.append(gstep([board([list(r) for r in M], "matrix", hl=[(i, j) for j in range(m)]), board([h], "heights")], vars={"row": i, "row best": b, "best": best}, check=f"row {i}: heights {h} → largest histogram rectangle {b} → best {best}", en="Each row is a histogram floor.", hi="Har row histogram ka floor.", title=f"row {i}"))
s2.append(step(vars={"answer": best}, check=f"answer = {best}", final=True, en="Done.", hi="Done."))
s1 = [step(check="try all (r1, c1)-(r2, c2) pairs: " + str((n * (n + 1) // 2) * (m * (m + 1) // 2)) + " rectangles, keep those that are all '1'", en="Enumerate.", hi="Enumerate.", title="idea"),
      gstep([board([list(r) for r in M], "matrix", ok=[(r, c) for r in (1, 2) for c in (2, 3, 4)])], vars={"best": 6}, check="largest all-'1' rectangle found: rows 1–2, cols 2–4 → 2·3 = 6", en="Found.", hi="Mila.", title="best"),
      step(vars={"answer": 6}, check="answer = 6", final=True, en="Done.", hi="Done.")]
DRY = {"brute": {"input": "4 × 5 matrix", "steps": s1}, "optimal": {"input": "4 × 5 matrix", "steps": s2}}
