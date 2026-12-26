from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

A = [1, 3, 5, 4, 7]; n = len(A)
dp = [1] * n; cnt = [1] * n; s = []
for i in range(n):
    notes = []
    for p in range(i):
        if A[p] < A[i]:
            if 1 + dp[p] > dp[i]: dp[i] = 1 + dp[p]; cnt[i] = cnt[p]; notes.append(f"via {A[p]}: longer → dp {dp[i]}, cnt = {cnt[i]}")
            elif 1 + dp[p] == dp[i]: cnt[i] += cnt[p]; notes.append(f"via {A[p]}: equal → cnt += {cnt[p]} = {cnt[i]}")
    s.append(step(arrays=[arr(A, "nums", hl=[i], ok=[p for p in range(i) if A[p] < A[i]]), arr(dp[:i + 1] + ["·"] * (n - i - 1), "dp", hl=[i]), arr(cnt[:i + 1] + ["·"] * (n - i - 1), "cnt", hl=[i])], vars={"i": i, "dp[i]": dp[i], "cnt[i]": cnt[i]}, check=f"i = {i} ({A[i]}): " + ("; ".join(notes) or "no smaller earlier element → dp 1, cnt 1"), en="Green = smaller earlier elements.", hi="Green = pehle ke chhote elements.", title=f"i = {i}"))
m = max(dp); tot = sum(cnt[i] for i in range(n) if dp[i] == m)
s.append(step(arrays=[arr(dp, "dp", ok=[i for i in range(n) if dp[i] == m]), arr(cnt, "cnt", ok=[i for i in range(n) if dp[i] == m])], vars={"max length": m, "answer": tot}, check=f"sum of cnt where dp = {m} → {tot}", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": "nums = [1, 3, 5, 4, 7]", "steps": s}}
