"""Capital and small letters, applied to every article when it is built. Only the case of letters changes.
- titles, topics and headings: Title Case, small words (a, of, to, ka, me ...) stay small
- sentences, bullets, table cells and labels of diagrams begin with a capital letter
- code stays as it is: anything in backticks, code blocks, names such as hashCode, main() or n = 5
"""
import re
SMALL = set("a an the and or but nor for in on of to at by with from as vs via per into than ka ki ke ko me se pe aur ya hi bhi to na".split())
KEYWORDS = set("""int long short byte char float double boolean void true false null public private protected static final abstract
class interface enum extends implements this super new return throw throws volatile synchronized transient native default var
instanceof import package goto const strictfp record sealed permits yield""".split())
ACRONYM = {w.lower(): w for w in "DP BFS DFS LIS LCS DSU BST JVM JDK JRE JIT API APIs HTTP HTTPS URL URLs SQL JSON XML YAML HTML CSS JPA JDBC JWT AOP DTO DTOs OOP CRUD MVC CAS XOR LRU LFU GCD MST".split()}
OPS = r"(?:[=<>≤≥≠≈+*/%&|^∈←−×·]|- |== |->)"
WORD = re.compile(r"[A-Za-z][A-Za-z'’]*")

def cap(w):
    return ACRONYM.get(w.lower()) or w[0].upper() + w[1:]

def plain(tok):
    "a normal word, not a name from code"
    core = tok.strip("\"'“”‘’*,;:!?.…()")
    if not core or re.search(r"[\d_@/\\<>=\[\]{}#$+&|]", core) or re.search(r"\w\(|\w\.\w", tok): return False
    return all(re.fullmatch(r"[A-Za-z]?[a-z'’]*", p) for p in core.split("-"))

CODE = r"(`[^`]*`|\w+(?:\.\w+)*\([^)]*\)|\([^)]*==[^)]*\)|\((?:byte|int|char)\)|\bT extends \w+|\? (?:extends|super)\b|String\[\] args|\bnew int\[\S+|\bjava Demo|ddl-auto|retry-count|\b[a-z] = [a-z] [+-] \d|\s+)"
def title(s, methods=()):
    "Title Case. methods: names of methods, written like wait()"
    keep = methods
    for w in methods: s = re.sub(rf"(?<![\w`(.]){w}(?![\w`(])", w + "()", s)
    parts = re.split(CODE, s); out = []; start = True
    words = [i for i, p in enumerate(parts) if p and not p.isspace()]
    for i, p in enumerate(parts):
        if not p or p.isspace(): out.append(p); continue
        core = p.strip("\"'“”‘’*,;:!?.…()")
        if i % 2 == 0 and plain(p) and not (len(core) == 1 and core != "a" and core.islower()) and core not in keep:
            last = words and i == words[-1]
            if start or last or core.lower() not in SMALL:
                bits = core.split("-")
                small = SMALL | {"th", "ta", "te", "ti", "mail"}   # K-th, jeet-ta, e-mail
                new = "-".join(cap(b) if b and (k == 0 or b.lower() not in small) else b for k, b in enumerate(bits))
                if re.fullmatch(r"[a-z]-th", core): new = core if core[0] in "ij" else new
                p = p.replace(core, new, 1)
            else: p = p.replace(core, core.lower(), 1)
        out.append(p)
        start = bool(re.search(r"[:?!.][\"'”’*)]*$", p)) or p in ("·", "→", "-", "–")
    return "".join(out)

LEAD = r"(\s*(?:[-*]\s+|\d+\.\s+)?(?:\*\*|[*_]|\d+\.\s+)*)"   # not after a quote or bracket: there it is data
def first(s, cell=False):
    "capital letter at the beginning"
    m = re.match(LEAD, s); i = m.end(); rest = s[i:]
    w = re.match(r"[a-z][a-z'’]*(?:-[a-z]+)*", rest)
    if not w: return s
    word, after = w.group(0), rest[w.end():]
    if re.match(r"[A-Z0-9_(\[{@/\\<>=.]", after) and not re.match(r"\.(\s|$|\*)", after): return s      # code: hashCode, dp[i], x.y
    if len(word) > 3 and word not in NAMES and re.match(r"\*\* = [a-z]+ [a-z*]", after): return s[:i] + cap(word) + after   # **commit** = keep everything
    if re.match(r"(?:\*\*)?\s*" + OPS, after) and word not in ("dp",): return s                         # n = 5
    if word in KEYWORDS and not (word in ("new", "this", "long", "short", "final", "default", "true", "false", "return") and re.match(r"\s+[a-z]", after)): return s
    if len(word) == 1 and not (word == "a" and re.match(r"\s+(?:\*\*)?(?!(?:ke|ka|ki|ko|me|se|pe|aur|lo|ya|to)\b)[a-z]{2,}", after)): return s
    if word in ("lh", "rh", "cnt", "idx", "bt", "sz", "arr", "nums", "ans", "cur", "prev", "lps", "ob", "th", "min-") or word in NAMES: return s
    if word == "dp": return s[:i] + "DP" + after if re.match(r"\s*(?:\+ [a-z]|(?:table|array|stack)\b)", after) else s
    return s[:i] + cap(word) + after
NAMES = set("lo hi ds des ser maxf maxi pse nse succ pred inc dec ind res spf tin adj freq dfs val temp fact horse flower tails".split())

# headings that name methods: lower-case English heading -> the method names in it
METHODS = {k: v.split() for k, v in {
 "wait, notify and notifyall": "wait notify notifyAll", "notify or notifyall?": "notify notifyAll",
 "sleep, join and yield": "sleep join yield", "sleep": "sleep", "join": "join", "yield": "yield",
 "interrupt: asking a thread to stop": "interrupt", "isinterrupted or interrupted?": "isInterrupted interrupted",
 "isalive, names, priority and daemon threads": "isAlive", "isalive, currentthread, setname": "isAlive currentThread setName",
 "start(), run() and names": "", "trylock and reentrant": "tryLock",
 "equals: when are two objects the same?": "equals", "== or equals? and the integer cache": "equals", "== and equals": "equals",
 "an interview trap: equals": "equals", "hashcode, and its contract with equals": "hashCode equals", "equals and hashcode": "equals hashCode",
 "getclass, instanceof, clone and finalize": "getClass clone finalize", "getclass": "getClass", "getclass or instanceof?": "getClass",
 "clone": "clone", "finalize and the thread methods": "finalize", "the object class and tostring": "toString", "tostring: the object as text": "toString",
 "name or tostring?": "name toString", "values, valueof, name and ordinal": "values valueOf name ordinal", "how does values work?": "values",
 "split, join, format and intern": "split join format intern", "split and join": "split join", "format": "format", "intern": "intern",
 "print, println, printf": "print println printf",
 "size, isempty and contains": "size isEmpty contains", "toarray: two versions": "toArray", "add and remove return true or false": "add remove",
 "ensurecapacity and trimtosize": "ensureCapacity trimToSize", "a small improvement in get": "get",
 "put, get and contains, step by step": "put get contains", "what put returns, and how add uses it": "put add", "containskey, get and remove": "containsKey get remove",
 "offer: up": "offer", "poll: down": "poll", "a consumer you use all the time: foreach": "forEach", "andthen and compose": "andThen compose",
 "filter, map, sorted, distinct, limit, skip": "filter map sorted distinct limit skip", "flatmap: lists inside a list": "flatMap", "peek: a look into the pipe": "peek",
 "foreach and tolist": "forEach toList", "reduce: many become one": "reduce", "sum, max and average need a number stream": "sum max average",
 "groupingby": "groupingBy", "partitioningby": "partitioningBy", "map, flatmap and filter on an optional": "map flatMap filter",
 "get and ispresent": "get isPresent", "orelse or orelseget?": "orElse orElseGet", "flatmap and filter": "flatMap filter",
 "compareandset: the double booking": "compareAndSet", "execute, submit and future": "execute submit", "three kinds of submit": "submit", "get and cancel": "get cancel",
 "@component, @componentscan and getbean": "getBean", "not only getbean counts": "getBean", "save does two things": "save", "save": "save", "update without save": "save",
 "why does prehandle return a boolean?": "preHandle", "posthandle or aftercompletion?": "postHandle afterCompletion", "queryforobject wants exactly one": "queryForObject",
 "refresh": "refresh", "merge: back onto the desk": "merge", "init, service, destroy": "init service destroy", "when, assert, verify": "", "where is add()?": "",
}.items()}

def text(s):
    out, code = [], False
    for l in s.split("\n"):
        if l.lstrip().startswith("```"): code = not code
        elif not code and l.strip() and not l.startswith("    "):
            if l.startswith("|"):
                c = re.split(r"(?<!\\)(\|)", l)
                l = "".join(x if x == "|" else first(x, True) for x in c)
            else: l = first(l)
        out.append(l)
    return "\n".join(out)

FIGCODE = re.compile(r"(java|javac|mvn|jdbc|localhost|equals|main|persist|merge|encode|matches|verify|contains|filter|map|save|to)(?![\w'])|add:|\w+-(admin|service|app|gateway)$")
TABLES = {"users", "roles", "organizations", "student", "course", "department"}
def fig(svg):
    tables = re.search(r">[a-z]+_[a-z]+<", svg)              # a drawing of database tables: their names are code
    def f(m):
        t = m.group(2)
        return m.group(0) if FIGCODE.match(t) and not re.match(r"(to|map) [a-z]", t) or tables and t in TABLES else m.group(1) + first(t) + "</text>"
    return re.sub(r"(<text [^>]*>)([^<]*)</text>", f, svg)

SKIP = {"code", "url", "links", "id", "codeKey", "type", "key", "level", "pseudo", "dry", "steps", "input", "output", "v", "at"}
def walk(o, k=None):
    if isinstance(o, dict) and k == "h": m = METHODS.get(o.get("en", "").lower(), ()); return {a: title(b, m) for a, b in o.items()}
    if isinstance(o, dict): return {a: (b if a in SKIP else walk(b, a if a not in ("en", "hi") else k)) for a, b in o.items()}
    if isinstance(o, list): return [walk(x, k) for x in o]
    if not isinstance(o, str): return o
    if k == "fig": return fig(o)
    if k in ("title", "h"): return title(o, METHODS.get(o.lower(), ()))
    return text(o)
