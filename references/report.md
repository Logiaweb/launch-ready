# Pass 10: Report

Measure one last time: production build, the same Lighthouse command as pass 0 with `--output-path=./.launch-ready/after.json`.

Then make the report page. Write the same content as JSON to `.launch-ready/report.json` (fields: `site`, `wins`, `scores` as `{name, before, after}`, `fixed` as `[area, line]`, `needs_you` as `[what, where, what I need, steps]` (steps: 3 to 7 short click-by-click steps with exact button names and full https:// addresses, shown in a collapsible panel; never a secret key), `phone`), and in the same command build the page:

`python3 .claude/skills/launch-ready/scripts/report.py .launch-ready/report.json .launch-ready/report.html`

(use the skill's real folder if it's installed elsewhere). It's the Logiaweb look, nothing to design. If the Artifact tool is available, publish `.launch-ready/report.html` and give the link; otherwise open it (`open .launch-ready/report.html` on Mac). Also show the short version below in the chat, and save it as `LAUNCH-REPORT.md` at the project root only if the person wants a file. Keep it short and in plain English.

```markdown
# Launch ready: <site name>

## Scores (mobile, Lighthouse)
| | Before | After |
|---|---|---|
| Performance | 54 | 96 |
| Accessibility | 81 | 100 |
| Best practices | 92 | 100 |
| SEO | 83 | 100 |

Biggest wins: <2-3 lines, e.g. "Images went from 14 MB to 1.2 MB", "Removed 2 test pages that were public">

## Fixed
- **Workspace**: <one line>
- **Placeholders**: <one line>
- **Mobile**: <one line>
- **Speed**: <one line>
- **SEO**: <one line>
- **Share image**: <one line>
- **AI search**: <one line>
- **Accessibility**: <one line>
- **Launch basics**: <one line>

## Needs you
1. <what> - <where> - <what I need from you>
2. ...

## Check on your phone
- [ ] <the short list from the mobile pass>
```

Rules:
- Real numbers only. If Lighthouse didn't run, drop the scores table and say so.
- "Needs you" is the most important part: everything fake, missing or undecided, with the file and section. If it's empty, say "Nothing: it's ready."
- End with one line: "Next: let's put it online. I recommend Vercel." Then go straight to pass 11 (`references/go-live.md`), unless the site is already live.
