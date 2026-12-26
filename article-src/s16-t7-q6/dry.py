from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

A = [1, 11, 2, 10, 4, 5, 2, 1]; n = len(A)
inc = [1] * n; dec = [1] * n; s = []
for i in range(n):
    for p in range(i):
        if A[p] < A[i]: inc[i] = max(inc[i], inc[p] + 1)
s.append(step(arrays=[arr(A, "nums"), arr(inc, "inc (ending at i, from left)", hl=list(range(n)))], check=f"inc = {inc}", en="LIS ending at each i.", hi="Har i pe khatam LIS.", title="inc"))
for i in range(n - 1, -1, -1):
    for q in range(i + 1, n):
        if A[q] < A[i]: dec[i] = max(dec[i], dec[q] + 1)
s.append(step(arrays=[arr(A, "nums"), arr(inc, "inc"), arr(dec, "dec (starting at i, from right)", hl=list(range(n)))], check=f"dec = {dec}", en="Decreasing run starting at each i.", hi="Har i se shuru decreasing.", title="dec"))
tot = [inc[i] + dec[i] - 1 for i in range(n)]; b = max(tot)
s.append(step(arrays=[arr(A, "nums"), arr(inc, "inc"), arr(dec, "dec"), arr(tot, "inc + dec − 1", ok=[i for i in range(n) if tot[i] == b])], vars={"answer": b}, check=f"best peak gives {b}", final=True, en="Max over peaks.", hi="Peaks ka max."))
DRY = {"optimal": {"input": "nums = [1, 11, 2, 10, 4, 5, 2, 1]", "steps": s}}
