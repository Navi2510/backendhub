from dryhelp import step, arr, rec
S = list("  -123x")
it = [step(arrays=[arr(S, "s", ptr={"i": 2}, dim=[0, 1])], vars={"sign": -1}, check="skip 2 spaces, read '-'", en="Spaces and sign.", hi="Spaces aur sign.", title="prefix")]
num = 0
for k, i in enumerate([3, 4, 5]):
    num = num * 10 + int(S[i])
    it.append(step(arrays=[arr(S, "s", ptr={"i": i}, ok=list(range(3, i + 1)))], vars={"num": num}, changed=["num"], check=f"num = {num // 10} * 10 + {S[i]} = {num}", en="Append the digit.", hi="Digit jodo.", title=f"digit {S[i]}"))
it.append(step(arrays=[arr(S, "s", ptr={"i": 6}, hl=[6])], vars={"answer": -123}, final=True, check="'x' is not a digit → stop", en="−1 × 123 = −123", hi="−1 × 123 = −123"))
r = [rec(["h(i=3,num=0)"], extra=[arr(S, "s", ptr={"i": 3})], check="'1' → num = 1", en="First digit.", hi="Pehla digit.", title="call 1"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)"], extra=[arr(S, "s", ptr={"i": 4})], check="'2' → num = 12", en="num is passed down.", hi="num neeche pass hota.", title="call 2"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)"], extra=[arr(S, "s", ptr={"i": 5})], check="'3' → num = 123", en="Next digit.", hi="Agla digit.", title="call 3"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)", "h(i=6,num=123)"], extra=[arr(S, "s", ptr={"i": 6}, hl=[6])], check="'x' → base case → return -123", en="Base case.", hi="Base case.", title="base"),
     rec([], vars={"answer": -123}, final=True, en="−123 is returned up through every call.", hi="−123 har call se upar return hota.")]
DRY = {"brute": {"input": 's = "  -123x"', "steps": it}, "optimal": {"input": 's = "  -123x"', "steps": r}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst

s = " -2147483649"; sign = -1; LIMIT = 2147483647 // 10
R = lambda v: "INT_MIN" if v == -2147483648 else ("INT_MAX" if v == 2147483647 else str(v))
t = RT("solve(i, num) calls; label = num / return value")
def h(i, num):
    t.call(f"i{i}", lab=f"num {num}")
    if i == len(s):
        t.snap(f"solve(i={i}, num={num}): i == n → base case 1, return sign·num = {sign * num}", en="String over.", hi="String khatam.", title=f"base 1", arrays=[lst(list(s), "s", ptr={"i": i - 1})], vars={"i": i, "num": num})
        t.ret(f"ret {sign * num}"); return sign * num
    ch = s[i]
    if not ch.isdigit():
        t.snap(f"solve(i={i}, num={num}): '{ch}' is not a digit → base case 2, return {sign * num}", en="First non-digit stops it.", hi="Pehla non-digit rok deta.", title="base 2", arrays=[lst(list(s), "s", ptr={"i": i}, hl=[i])], vars={"i": i, "num": num})
        t.ret(f"ret {sign * num}"); return sign * num
    d = int(ch)
    if num > LIMIT or (num == LIMIT and d > 7):
        r = 2147483647 if sign == 1 else -2147483648
        why = f"num {num} > limit {LIMIT}" if num > LIMIT else f"num == limit {LIMIT} and digit {d} > 7"
        t.snap(f"solve(i={i}, num={num}): {why} → num·10 + {d} = {num * 10 + d} won't fit → base case 3, return {r}", en="Overflow caught BEFORE multiplying.", hi="Multiply se PEHLE overflow pakda.", title="base 3: overflow", arrays=[lst(list(s), "s", ptr={"i": i}, hl=[i])], vars={"i": i, "num": num, "digit": d, "limit": LIMIT, "sign": sign})
        t.ret(f"ret {R(r)}"); return r
    nn = num * 10 + d
    t.snap(f"solve(i={i}, num={num}): digit {d}, num ≤ limit → safe; call solve({i + 1}, {num}·10 + {d} = {nn})", en="Check first, then add the digit in the next call.", hi="Pehle check, phir digit agli call me.", title=f"digit {d}", arrays=[lst(list(s), "s", ptr={"i": i}, hl=[i])], vars={"i": i, "num": num, "digit": d, "limit": LIMIT})
    r = h(i + 1, nn)
    t.label(f"ret {R(r)}")
    t.ret(f"ret {R(r)}"); return r
t.snap("skip 1 space (i = 1), '-' → sign = −1, i = 2; call solve(2, 0)", en="Pre-processing before the recursion.", hi="Recursion se pehle tayaari.", title="setup", arrays=[lst(list(s), "s", ptr={"i": 2})], vars={"i": 2, "sign": -1}, cur=None)
res = h(2, 0)
t.snap(f"every call just passes {res} up → answer INT_MIN", en="Clamped to INT_MIN.", hi="INT_MIN pe clamp.", final=True, vars={"answer": res}, cur=None)
DRY["better"] = {"input": 's = " -2147483649"', "steps": t.steps()}

# ===== optimal: iterative int with pre-check =====
S2 = list("-91283472332"); LIM = 214748364
st = [step(arrays=[arr(S2, "s", ptr={"i": 0}, hl=[0])], vars={"sign": -1, "i": 1, "num": 0, "limit": LIM}, check="no spaces; '-' → sign = −1, i = 1", en="Sign read.", hi="Sign padha.", title="prefix")]
num = 0
for i in range(1, len(S2)):
    d = int(S2[i])
    if num > LIM or (num == LIM and d > 7):
        st.append(step(arrays=[arr(S2, "s", ptr={"i": i}, hl=[i], ok=list(range(1, i)))], vars={"i": i, "digit": d, "num": num, "limit": LIM}, check=f"check: num {num} > limit {LIM} → num·10 + {d} would overflow → return INT_MIN", en="Caught BEFORE multiplying.", hi="Multiply se PEHLE pakda.", title=f"digit {d}: overflow"))
        break
    st.append(step(arrays=[arr(S2, "s", ptr={"i": i}, ok=list(range(1, i + 1)))], vars={"i": i, "digit": d, "num": num * 10 + d}, changed=["num"], check=f"check: {num} ≤ {LIM} → safe; num = {num}·10 + {d} = {num * 10 + d}", en="Check, then add.", hi="Check, phir jodo.", title=f"digit {d}"))
    num = num * 10 + d
st.append(step(vars={"answer": -2147483648}, final=True, check="answer = INT_MIN = −2147483648", en="Clamped.", hi="Clamp."))
DRY["optimal"] = {"input": 's = "-91283472332"', "steps": st}
