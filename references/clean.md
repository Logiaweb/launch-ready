# Pass 1: Clean the workspace

Goal: only what the site needs is left in the project. Leftovers make the site heavier, can be published by accident (a test page is a live page), and confuse the AI in later sessions.

## Find

- **Test and variation pages.** Any route that isn't part of the real site: folders or files named like `*variation*`, `*test*`, `*old*`, `*draft*`, `*copy*`, `*playground*`, `*demo*`, `v1`, `v2`. In Next.js every folder with a `page.tsx` under `app/` is a public page; in Astro every file in `src/pages/`. **These are live on the internet once deployed.** Top priority.
- **Leftover files at the project root or in `public/`:** screenshots, exported images, HTML mock-ups, zip files, `.DS_Store`, old copies of the site (`site-v1/`, `backup/`).
- **Unused components and images.** Files nothing imports or links to. Check before listing: search the code for the file name (without extension) and for the path.
- **Unused packages.** Run `npx -y knip --no-progress` if the project is JS/TS (it lists unused files, exports and dependencies). Treat its output as a lead, not a verdict: config files, fonts and things loaded by name can look unused.
- **Debug code:** `console.log`, commented-out blocks longer than a few lines, `debugger`.
- **Starter leftovers:** the framework's default README, `vercel.svg` / `next.svg` / `file.svg` / `globe.svg` / `window.svg` in `public/`, the starter favicon.

## Act

1. Show one list, grouped: **Live test pages**, **Leftover files**, **Unused code and images**, **Unused packages**. For each item: path + a few words of why.
2. Ask once: "Move these to `_archive/` (outside the site, nothing lost), or delete?" Default to `_archive/` at the project's parent level or a git-ignored `_archive/` folder, so nothing ships.
3. On yes: move/delete, remove unused packages with the project's package manager (look at the lockfile: `pnpm-lock.yaml` → pnpm, `yarn.lock` → yarn, `bun.lockb` → bun, else npm).
4. Remove `console.log` and `debugger` without asking. Keep `console.error` in real error handling.
5. If the README is the framework's default, replace it with 5-10 lines: what the site is, how to run it, how to deploy. No invented facts.
6. Build. Commit: `launch-ready: clean the workspace`.

## Don't

- Don't delete anything you haven't confirmed is unused.
- Don't touch `.env*` files, lockfiles (except through the package manager), or anything in `.git`.
- Don't remove an exploration folder the person may want for later (variations, moodboards): archive it.
