"""Reads article-src/java-lectures/NN.md: one file per lecture, many topics in it, each topic gets its own page.

##### Topic title
=== quick             one "- english || hinglish" per line (also for: === key)
=== sec 2:37 | English heading || Hinglish heading        (2:37 = where it is in the video, optional)
@fig name             picture from NN_figs.py    @code name   name.java    @output text (use \\n)
english text, then a line with ~~~, then the hinglish text
=== gotchas           "- mistake en || hi >> fix en || hi"

The page id is java-s<lecture>-t1-q<position>. Ticks are saved by id, so add new topics at the END of a lecture.
"""
import re
def pair(t):
    a, _, b = t.partition("||"); u = lambda x: x.strip().replace("\\|", "|")   # write \\|\\| for the || operator here
    return {"en": u(a), "hi": u(b or a)}
def secs(t):
    n = 0
    for p in t.split(":"): n = n * 60 + int(p)
    return n
def lecture(path, figs, n, vid):
    """one lecture file = many topics, each starting with '##### Title'"""
    return [topic(t, figs, n, vid, path.name) for t in re.split(r"^##### ", path.read_text(encoding="utf-8"), flags=re.M)[1:]]
def topic(text, figs, n, vid, path):
    parts = re.split(r"^=== ", text, flags=re.M)
    A = {"type": "topic", "title": parts[0].strip(), "links": [{"name": f"Lecture {n} on YouTube", "url": f"https://www.youtube.com/watch?v={vid}"}], "sections": []}
    for p in parts[1:]:
        h, _, b = p.partition("\n"); b = b.strip("\n")
        if h.strip() in ("quick", "key"):
            q = [pair(l[2:]) for l in b.splitlines() if l.startswith("- ")]
            A["quick" if h.strip() == "quick" else "keyPoints"] = {k: [x[k] for x in q] for k in ("en", "hi")}
        elif h.strip() == "gotchas":
            A["gotchas"] = [dict(zip("mf", map(pair, l[2:].split(">>")))) for l in b.splitlines() if l.startswith("- ")]
        else:
            m = re.match(r"sec\s*([\d:]*)\s*\|(.*)", h); s = {"h": pair(m[2])}
            if m[1]: s["at"] = m[1]; s["url"] = f"https://www.youtube.com/watch?v={vid}&t={secs(m[1])}s"
            keep = []
            for l in b.splitlines():
                c = re.match(r"@(fig|code|output) (.*)", l)
                if not c: keep.append(l)
                elif c[1] == "fig": s["fig"] = figs[c[2].strip()]
                elif c[1] == "code": s["codeKey"] = c[2].strip()
                else: s["output"] = c[2].replace("\\n", "\n")
            en, sep, hi = "\n".join(keep).partition("\n~~~\n")
            if not sep: raise SystemExit(f"{path}: no ~~~ in section {h}")
            if any("\n\n" in x for x in "\n".join(keep).split("```")[1::2]): raise SystemExit(f"{path}: blank line inside a code block, section {h}")
            s["body"] = {"en": en.strip(), "hi": hi.strip()}; A["sections"].append(s)
    return A
