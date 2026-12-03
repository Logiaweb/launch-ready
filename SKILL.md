---
name: launch-ready
description: Gets a finished website ready to go live. Saves a version first, then runs one pass at a time - clean the workspace, hunt placeholders (fake quotes, sample prices, dead links), make it feel native on phones, speed it up, SEO, a link-preview image, GEO (being found and quoted by ChatGPT, Claude and Perplexity), accessibility and launch basics - then a report of what was fixed, the before/after scores and what only the owner can do, and finally walks them to a live site on Vercel with analytics on, and stops once it's live. Use when someone says their site is done, wants to launch, publish or put it online, asks for an SEO, GEO, performance, speed, mobile or responsive check, wants an Open Graph / share image, or asks to clean up the project before shipping. Works on Next.js, Astro, Vite/React, SvelteKit and plain HTML sites.
---

# Launch ready

The site looks finished. This skill makes it **ready**: nothing fake left on the page, fast, right on a phone, findable on Google and by AI search, and looking good when the link is shared.

The person running it is usually a designer, not a developer. Talk in plain English. Say what you found and why it matters in one line, fix it, move on. No jargon without a short explanation the first time.

## Rules

1. **Save a version before touching anything**, and commit after every pass, so any pass can be undone on its own (`git revert`).
2. **Never delete without a list and a yes.** Show what you want to delete or move, wait for the OK. Prefer moving to `_archive/` over deleting.
3. **Never invent facts.** Prices, testimonials, names, numbers, legal text, addresses, claims: if one is missing or fake, it goes on the "Needs you" list. You may write *structure* (meta tags, schema, alt text that describes what an image shows), not *facts about the business*.
4. **Don't redesign.** This pass keeps the design, copy and layout as they are. If a fix would change how something looks (contrast, tap target size), make the smallest change and mention it.
5. **Don't break the build.** Run the build after each pass that changed code. If it fails, fix it before moving on.
6. **One pass at a time.** Finish, commit, give a 2-4 line update, then start the next. Each pass has its own guide in `references/`: read it when you get to that pass, not before.

## The passes

| # | Pass | Guide |
|---|---|---|
| 0 | Save a version, scan, measure | this file |
| 1 | Clean the workspace | `references/clean.md` |
| 2 | Placeholder hunt | `references/placeholders.md` |
| 3 | Mobile | `references/mobile.md` |
| 4 | Speed | `references/performance.md` |
| 5 | SEO | `references/seo.md` |
| 6 | Share image | `references/share-image.md` |
| 7 | GEO (AI search) | `references/geo.md` |
| 8 | Accessibility | `references/accessibility.md` |
| 9 | Launch basics | `references/launch.md` |
| 10 | Report | `references/report.md` |
| 11 | Go live (Vercel, domain, analytics) | `references/go-live.md` |

If the person asks for only one thing ("just do SEO", "check mobile"), run pass 0, then only that pass, then a short report. If the site is already live, skip pass 11.

## Pass 0: save, scan, measure

1. **Save a version.** If the project isn't a git repo, run `git init` and make a first commit. If there are uncommitted changes, commit them as `Before launch-ready`. Tell the person: "I saved a version first, so everything I do can be undone."
2. **Scan.** Run the scan script from the project folder (the one with `package.json` or `index.html`):

   ```bash
   python3 <this skill's folder>/scripts/scan.py .
   ```

   It is read-only. It reports the framework, heavy images, placeholder text, dead links, leftover files and pages, what SEO/GEO files exist, and mobile red flags. Use it as the to-do list for the passes; confirm each finding by reading the file before you act on it.
3. **Measure the "before".** Build the production version and run Lighthouse on it, mobile settings (the default):

   ```bash
   npm run build && npm run start   # or the project's equivalent, in the background
   npx -y lighthouse http://localhost:3000 --quiet --chrome-flags="--headless=new" --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=./.launch-ready/before.json
   ```

   Keep `.launch-ready/` out of git (add it to `.gitignore`). Write down the four scores. If Lighthouse can't run (no Chrome), say so, skip the numbers, and carry on: the passes still work without them.
4. **Tell the person the plan** in a few lines: what the scan found per pass (counts, not lists), and that you'll go pass by pass.

## Talking to the person

- After each pass: what changed (one line each, grouped), what was left for them, and the next pass. 2-6 lines.
- Ask only when you need a decision: deleting files, a content choice, spending credits, anything on the "Needs you" side. Batch questions; don't ask one at a time.
- When something can only be checked on a real phone or a live domain, say so instead of claiming it's done.

## Done means

- The build passes and the console is free of errors.
- Every pass is committed on its own.
- The report (pass 10) is shown, with the before/after scores and the "Needs you" list.
- The site is live on its domain with analytics on (pass 11). **Then stop**: no new audits or suggestions after "Your site is live".
