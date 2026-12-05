#!/usr/bin/env python3
"""Turn the launch report into one branded page (Logiaweb look, works offline and as a claude.ai artifact).

Usage: python3 report.py .launch-ready/report.json .launch-ready/report.html

report.json:
{
  "site": "Seal",
  "wins": ["Images went from 14 MB to 1.2 MB", "..."],
  "scores": [{"name": "Performance", "before": 54, "after": 96}, ...],   # leave out if Lighthouse didn't run
  "fixed": [["Workspace", "one line"], ["Placeholders", "one line"], ...],
  "needs_you": [["What", "Where", "What I need from you", ["Step 1", "Step 2"]], ...],  # steps optional; empty list = ready
  "phone": ["Open the menu and close it", "..."]
}
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from brand import brand  # noqa: E402

e = html.escape

CSS = """
*{box-sizing:border-box;min-width:0}
body{margin:0;font:17px/1.55 var(--lw-font);overflow-x:clip}
h1,h2,h3,p{margin:0}
h1,h2,h3{font-weight:600;letter-spacing:-.03em;line-height:1.06;text-wrap:balance}
h1{font-size:clamp(36px,5.2vw,58px);letter-spacing:-.045em;overflow-wrap:anywhere}
h2{font-size:clamp(24px,2.6vw,30px);margin-bottom:18px}
.wrap{max-width:1080px;margin:0 auto;padding-inline:max(5vw,16px)}
.top{padding-block:clamp(44px,6vw,88px) 32px}
.lw-logo{margin-bottom:36px}
.wins{margin-top:18px;display:grid;gap:6px;color:var(--lw-mute);font-size:19px;max-width:62ch;padding:0;list-style:none}
section{padding-block:clamp(28px,4vw,48px)}
.scores{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.card{background:linear-gradient(180deg,#fff 0%,#fcfcfc 100%);border-radius:20px;box-shadow:var(--lw-shadow);padding:22px}
.score .n{display:flex;align-items:baseline;gap:10px;margin-top:10px}
.score b{font-size:52px;font-weight:600;letter-spacing:-.05em;line-height:1}
.score s{color:var(--lw-faint);text-decoration:none;font-size:17px}
.score s::after{content:" before"}
.score .bar{height:6px;border-radius:9px;background:var(--lw-line);margin-top:16px;overflow:hidden}
.score .bar i{display:block;height:100%;background:var(--lw-ink);border-radius:9px}
.score span{color:var(--lw-mute)}
.rows{padding:6px 22px}
.row{display:grid;grid-template-columns:180px minmax(0,1fr);gap:8px 24px;padding-block:14px;border-top:1px solid var(--lw-line)}
.row:first-child{border-top:0}
.row b{font-weight:600}.row span{color:var(--lw-mute)}
.needs{background:var(--lw-soft);color:var(--lw-soft-ink);box-shadow:0 0 0 1px var(--lw-soft-line);border-radius:20px;padding:clamp(22px,4vw,36px)}
.needs h2{color:var(--lw-soft-ink)}
.needs>p{opacity:.85}
.need{border-top:1px solid var(--lw-soft-line)}
.need:first-of-type{border-top:0}
.need summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:28px minmax(0,1fr) 32px;gap:4px 12px;align-items:start;padding-block:16px}
.need summary::-webkit-details-marker{display:none}
.need summary .i{font:14px/1.9 var(--lw-mono);opacity:.7}
.need summary b{font-weight:600}
.need summary small{display:block;font-size:inherit;opacity:.85;margin-top:2px}
.need summary .w{opacity:.7}
.need summary .arr{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:#fff;box-shadow:0 0 0 1px var(--lw-soft-line);transition:transform .2s}
.need summary .arr::before{content:"";width:8px;height:8px;border-right:1.6px solid currentColor;border-bottom:1.6px solid currentColor;transform:translateY(-2px) rotate(45deg)}
.need[open] summary .arr{transform:rotate(180deg)}
.need summary:focus-visible{outline:2px solid var(--lw-soft-ink);outline-offset:4px;border-radius:8px}
.need ol{margin:0 0 18px 40px;padding:16px 20px 16px 36px;background:#fff;border-radius:14px;display:grid;gap:8px;color:var(--lw-ink)}
.need ol a{color:inherit}
.need .one{cursor:default}
@media(max-width:600px){.need summary{grid-template-columns:24px minmax(0,1fr) 32px;gap:4px 10px}.need ol{margin-left:0;padding:14px 16px 14px 32px}}
.phone{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.phone li{display:flex;gap:12px;align-items:baseline}
.phone li::before{content:"";flex:none;width:16px;height:16px;border-radius:5px;box-shadow:inset 0 0 0 1.5px #cfcfcf;transform:translateY(2px)}
.next{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px 24px}
.next p{color:var(--lw-mute);max-width:52ch}
.next h2{margin-bottom:6px}
@media(max-width:800px){.scores{grid-template-columns:repeat(2,minmax(0,1fr))}.row{grid-template-columns:minmax(0,1fr);gap:2px}}
"""


def needs_block(needs):
    """Needs you: each item is [what, where, what I need] plus an optional 4th entry, a list of steps shown in a collapsible panel."""
    if not needs:
        return '<section><div class="needs"><h2>Needs you</h2><p>Nothing: it\'s ready.</p></div></section>'
    out = ['<section><div class="needs"><h2>Needs you</h2>']
    for i, n in enumerate(needs, 1):
        steps = n[3] if len(n) > 3 and n[3] else []
        head = (f'<span class="i">{i:02d}</span><span><b>{e(n[0])}</b> <span class="w">({e(n[1])})</span>'
                f'<small>{e(n[2])}</small></span>')
        if steps:
            out.append(f'<details class="need"><summary>{head}<span class="arr" aria-hidden="true"></span></summary>'
                       '<ol>' + "".join(f"<li>{link(s)}</li>" for s in steps) + '</ol></details>')
        else:
            out.append(f'<div class="need"><div class="one" style="display:grid;grid-template-columns:28px minmax(0,1fr);gap:4px 12px;padding-block:16px">{head}</div></div>')
    out.append("</div></section>")
    return "".join(out)


def link(text):
    """Escape a step and turn any https:// address in it into a link."""
    import re
    return re.sub(r"(https://[^\s<)]+[^\s<).,;:])", r'<a href="\1" target="_blank" rel="noopener">\1</a>', e(text))


def page(d):
    site = e(d.get("site", "your site"))
    out = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>Launch ready: {site}</title><style>LOGIAWEB_STYLE{CSS}</style></head><body>',
           f'<header class="wrap top"><a class="lw-logo" href="https://logiaweb.net" target="_blank" rel="noopener">LOGIAWEB_LOGO</a><h1>{site} is ready to <em>launch</em></h1>']
    if d.get("wins"):
        out.append('<ul class="wins">' + "".join(f"<li>{e(w)}</li>" for w in d["wins"]) + "</ul>")
    out.append("</header><main class=\"wrap\">")
    if d.get("scores"):
        out.append('<section><h2>Scores on a phone</h2><div class="scores">')
        for s in d["scores"]:
            out.append(f'<div class="card score"><span>{e(s["name"])}</span><div class="n"><b>{int(s["after"])}</b><s>{int(s["before"])}</s></div>'
                       f'<div class="bar"><i style="width:{max(0, min(100, int(s["after"])))}%"></i></div></div>')
        out.append("</div></section>")
    if d.get("fixed"):
        out.append('<section><h2>What was fixed</h2><div class="card rows">' +
                   "".join(f'<div class="row"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in d["fixed"]) + "</div></section>")
    out.append(needs_block(d.get("needs_you", [])))
    if d.get("phone"):
        out.append('<section><h2>Check on your phone</h2><ul class="phone">' + "".join(f"<li>{e(p)}</li>" for p in d["phone"]) + "</ul></section>")
    out.append('<section><div class="card next"><div><h2>Next: put it online</h2><p>I recommend Vercel. Say "let\'s go live" in the chat and I\'ll walk you through it, up to analytics.</p></div>'
               '<a class="lw-cta" href="https://vercel.com/new" target="_blank" rel="noopener">Open Vercel</a></div></section>')
    out.append("</main></body></html>")
    return brand("".join(out))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    pathlib.Path(sys.argv[2]).write_text(page(data), encoding="utf-8")
    print(sys.argv[2])
