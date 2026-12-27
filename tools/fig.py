"""Small SVG diagrams for topic articles. Colours come from the page theme (classes in index.html)."""
from html import escape
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o = w, h, label, []
    def box(s, x, y, w, h, text, kind="", sub=""):
        """kind: '' plain, 'a' accent, 'k' solid, 'o' outline only"""
        s.o.append(f'<rect class="fb {kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/>')
        ls = text.split("\n"); n = len(ls) + (1 if sub else 0); y0 = y + h / 2 - (n - 1) * 9.5 + 5
        for i, l in enumerate(ls): s.o.append(f'<text class="ft {kind}" x="{x+w/2}" y="{y0+i*19}">{escape(l)}</text>')
        if sub: s.o.append(f'<text class="fs {kind}" x="{x+w/2}" y="{y0+len(ls)*19}">{escape(sub)}</text>')
        return s
    def arrow(s, x1, y1, x2, y2, label="", dx=0, dy=-8):
        s.o.append(f'<line class="fl" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#fa)"/>')
        if label: s.text((x1+x2)/2+dx, (y1+y2)/2+dy, label)
        return s
    def text(s, x, y, t, kind="", anchor="middle"):
        s.o.append(f'<text class="fs {kind}" x="{x}" y="{y}" style="text-anchor:{anchor}">{escape(t)}</text>'); return s
    def frame(s, x, y, w, h, title, kind=""):
        s.o.append(f'<rect class="ff {kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/><text class="fh {kind}" x="{x+16}" y="{y+25}">{escape(title)}</text>'); return s
    def svg(s):
        return (f'<svg viewBox="0 0 {s.w} {s.h}" style="min-width:{min(s.w,560)}px" role="img" aria-label="{escape(s.label,quote=True)}"><defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="fm" d="M0 0L10 5L0 10z"/></marker></defs>' + "".join(s.o) + "</svg>")
