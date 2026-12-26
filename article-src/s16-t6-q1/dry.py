from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

P = [7, 1, 5, 3, 6, 4]; n = len(P)
s1 = []; best = 0
for i in range(n):
    row = [P[j] - P[i] if j > i else "·" for j in range(n)]
    bi = max([P[j] - P[i] for j in range(i + 1, n)], default=0)
    best = max(best, bi)
    s1.append(step(arrays=[arr(P, "prices", hl=[i]), arr(row, f"sell − buy (buy day {i})", ok=[j for j in range(i + 1, n) if P[j] - P[i] == bi and bi > 0])], vars={"buy day": i, "best": best}, check=f"buy at {P[i]}: best sell gives {bi} → best = {best}", en="Every later day as the sell day.", hi="Baad ka har din sell.", title=f"i = {i}"))
s1.append(step(vars={"answer": best}, check=f"answer = {best}", final=True, en="Done.", hi="Done."))
s2 = []; mini = P[0]; prof = 0
s2.append(step(arrays=[arr(P, "prices", hl=[0])], vars={"mini": mini, "profit": prof}, check="mini = prices[0]", en="Start.", hi="Shuru.", title="start"))
for i in range(1, n):
    c = P[i] - mini; prof = max(prof, c); old = mini; mini = min(mini, P[i])
    s2.append(step(arrays=[arr(P, "prices", hl=[i], ok=[P.index(old)])], vars={"i": i, "sell today": f"{P[i]} − {old} = {c}", "profit": prof, "mini": mini}, check=f"day {i}: sell at {P[i]} after buying at {old} → {c}; profit = {prof}; mini = {mini}", en="Profit first, then minimum.", hi="Pehle profit, phir minimum.", title=f"i = {i}"))
s2.append(step(vars={"answer": prof}, check=f"answer = {prof}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": "prices = [7, 1, 5, 3, 6, 4]", "steps": s1}, "optimal": {"input": "prices = [7, 1, 5, 3, 6, 4]", "steps": s2}}
