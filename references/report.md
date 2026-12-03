# Pass 10: Report

Measure one last time: production build, the same Lighthouse command as pass 0 with `--output-path=./.launch-ready/after.json`.

Then show the report in the chat (and save it as `LAUNCH-REPORT.md` at the project root only if the person wants a file). Keep it short and in plain English.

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

## Before you go live
- [ ] <only the relevant items from the launch checklist>

## Check on your phone
- [ ] <the short list from the mobile pass>
```

Rules:
- Real numbers only. If Lighthouse didn't run, drop the scores table and say so.
- "Needs you" is the most important part: everything fake, missing or undecided, with the file and section. If it's empty, say "Nothing: it's ready."
- End with one line on what to run next time: "After big changes, run launch-ready again (or just the pass you need: 'launch-ready mobile', 'launch-ready speed')."
