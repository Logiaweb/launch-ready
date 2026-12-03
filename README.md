# launch-ready

A Claude skill that gets a finished website ready to go live. It saves a version first, then works through one pass at a time:

1. Clean the workspace (test pages, leftover files, unused code and packages)
2. Placeholder hunt (fake quotes, sample prices, dead links, forms that go nowhere)
3. Mobile (layout at phone and tablet width, and the fixes that make it feel native on a phone)
4. Speed (images, fonts, scripts, with before/after Lighthouse scores)
5. SEO
6. Share image (the card people see when the link is shared, built in code or drawn in Limora AI)
7. GEO (being found and quoted by ChatGPT, Claude and Perplexity)
8. Accessibility
9. Launch basics

It ends with a short report: what was fixed, the scores before and after, and a "Needs you" list of everything only you can provide.

## Install

Copy this folder into your project's `.claude/skills/` folder (or `~/.claude/skills/` to use it in every project). Then tell Claude "my site is done, get it launch ready", or ask for a single pass: "launch-ready mobile", "launch-ready SEO".

## Credits

The mobile pass builds on MIT-licensed work, see `NOTICES.md`.

## Report page

The final report is also a one-page HTML report in the Logiaweb look (`scripts/report.py`). Fonts: Inter Tight and Instrument Serif, both under the SIL Open Font License (`assets/OFL-*.txt`).
