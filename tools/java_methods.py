"""Method examples at the end of the Java lectures (from lecture 30 on).
article-src/java-lectures/NN_api.txt -> runs every program -> NN_api.json (used by build_articles.py)
  @@ ClassName | english heading || hinglish heading      ~ intro en || hi      %import ...   %decl line (inside the class)
  # comment en || hi     ? expression (its value is printed)     ! statement     T Exception | statement     - empty line
The result beside a line and the output are taken from the real run, never typed by hand."""
import json, re, subprocess, sys, tempfile, os, pathlib
src = pathlib.Path(__file__).resolve().parent.parent / "article-src" / "java-lectures"
env = {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}
WIDE = 92
def lang(line, i):                       # "code // en || hi" -> one language
    m = re.match(r"(.*?)// (.*) \|\| (.*)$", line)
    return (m[1] + "// " + m[2 + i]).rstrip() if m else line
def wrap(ind, text):                     # long comments go over two lines
    out, cur = [], ""
    for w in text.split():
        if len(ind) + 3 + len(cur) + 1 + len(w) > WIDE and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return [f"{ind}// {x}" for x in out + [cur]]
def program(name, imp, decl, body, i, res=None):
    """i: language, res: results of the lines (None = version with marks, to find them)"""
    L, q = imp + ([""] if imp else []) + [f"public class {name} {{"], 0
    for d in decl:
        x = lang("    " + d, i).rstrip(); s = x.lstrip()
        L += wrap(x[:len(x) - len(s)], s[3:]) if s.startswith("// ") else [x]
    if decl: L.append("")
    L.append("    public static void main(String[] args) throws Exception {"); ind = "        "
    def beside(line):
        nonlocal q
        r = None if res is None else res.get(q); q += 1
        if r is None: return line
        if len(line) + len(r) + 6 > WIDE + 8: return f"{line}\n{ind}// => {r}"
        return f"{line}\x02{r}"
    def mark():
        return [f'{ind}System.out.println("\\u0001{q}\\u0001");'] if res is None else []
    for k, t in body:
        if k == "#": L += wrap(ind, t.split(" || ")[i].strip())
        elif k == "-": L.append("")
        elif k == "!":
            x = lang(ind + t, i); s = x.lstrip()
            L += wrap(x[:len(x) - len(s)], s[3:]) if s.startswith("// ") else [x]
            if res is None and not t.startswith(" ") and t.endswith(";"): L.append(f'{ind}System.out.println("\\u0001x\\u0001");')
        elif k == "?": 
            L += mark()
            if "System.out" in t: q += 1; L.append(f"{ind}System.out.println({t});")   # prints something itself: only the output shows it
            else: L.append(beside(f"{ind}System.out.println({t});"))
            if res is None: L.append(f'{ind}System.out.println("\\u0001x\\u0001");')
        elif k == "T":
            ex, st = t.split(" | ", 1)
            q += 1; L += [f"{ind}try {{", f"{ind}    {st}", f"{ind}}} catch ({ex} ex) {{", f'{ind}    System.out.println("{ex}");', f"{ind}}}"]
    out = []                             # results of one block stand below each other
    for b in "\n".join(L + ["    }", "}"]).split("\n\n"):
        ls = [l.split("\x02") for l in b.split("\n")]; w = max((len(l[0]) for l in ls if len(l) > 1), default=0)
        out.append("\n".join(f"{l[0].ljust(w)}  // {l[1]}" if len(l) > 1 else l[0] for l in ls))
    return "\n\n".join(out) + "\n"
def run(name, code):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / f"{name}.java"; f.write_text(code, encoding="utf-8")
        r = subprocess.run(["java", str(f)], capture_output=True, text=True, env=env, timeout=60)
    if r.returncode or r.stderr.strip(): raise SystemExit(f"{name}: {r.stderr[:1500]}")
    return r.stdout
def make(n):
    f = src / f"{n:02d}_api.txt"; S = []
    for part in re.split(r"^@@ ", f.read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, *ls = part.rstrip("\n").split("\n"); name, h = head.split(" | ", 1)
        imp, decl, body, intro = [], [], [], None
        for l in ls:
            if l.startswith("%import"): imp.append(l[1:])
            elif l.startswith("%decl"): decl.append(l[6:])
            elif l.startswith("~ "): intro = l[2:]
            elif l == "-": body.append(("-", ""))
            elif l[:2] in ("# ", "? ", "! ", "T "): body.append((l[0], l[2:]))
            else: raise SystemExit(f"{n} {name}: {l}")
        raw = run(name, program(name, imp, decl, body, 0)); P = re.split(r"\x01(\d+|x)\x01\n", raw)
        res = {int(a): b[:-1] for a, b in zip(P[1::2], P[2::2]) if a != "x" and b.count("\n") == 1}
        code = {k: program(name, imp, decl, body, i, res) for i, k in enumerate(("en", "hi"))}
        out = run(name, code["en"])
        if out != run(name, code["hi"]) or out != re.sub(r"\x01(\d+|x)\x01\n", "", raw): raise SystemExit(f"{name}: output is not always the same")
        two = lambda t: dict(zip(("en", "hi"), (x.strip() for x in t.split(" || "))))
        S.append({"h": two(h), "body": two(intro), "code": {"java": {k: v.strip("\n") for k, v in code.items()}}, "output": out.rstrip("\n")})
        print(n, name, "ok")
    (src / f"{n:02d}_api.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or sorted(p.name[:2] for p in src.glob("*_api.txt"))): make(n)
