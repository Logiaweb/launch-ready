# Pass 4: Speed

Goal: the page shows up fast on an average phone on mobile data, and doesn't jump around while loading. Google uses this for ranking, and people leave slow pages.

The three numbers that matter (Core Web Vitals), in plain words:
- **LCP**: how long until the biggest thing on screen (usually the hero image or title) appears. Aim under 2.5s.
- **CLS**: how much the page jumps while loading. Aim under 0.1.
- **INP**: how fast the page reacts to a tap. Aim under 200ms.

Use the Lighthouse "before" report from pass 0 (`.launch-ready/before.json`): its "opportunities" and "diagnostics" point at the real problems. Fix the biggest first.

## Images (almost always the biggest win)

- **Heavy files.** The scan lists images over 300 KB. Designer exports and AI-generated PNGs are often 1-5 MB each.
- **Right format.** Photos and 3D renders → WebP or AVIF. Flat illustrations with transparency → WebP (lossless if needed) or SVG. Keep PNG only when nothing else works.
- **Right size.** Never ship an image much bigger than it's ever displayed: a 4000px image in a 600px card wastes ~95%. Max ~2x the largest displayed width.
- **Compress** with `sharp` (Node) or `cwebp`. For example: `npx -y sharp-cli -i input.png -o output.webp --format webp --quality 80` (check quality by eye; 75-85 is usually invisible). Keep the originals in `_archive/` or the design folder, not in `public/`.
- **Framework image component.** Next.js: `next/image` with `width`/`height` (or `fill` + `sizes`), and `priority` (Next 15) / `preload` (Next 16+, check the installed version's docs) on the hero image only. Astro: `<Image />`. Plain HTML: `width` and `height` attributes, `loading="lazy"` and `decoding="async"` on everything below the first screen, `fetchpriority="high"` on the hero image.
- **Every image has width and height** (or an aspect ratio) so the page doesn't jump (CLS).
- **Videos:** compress (H.264 MP4, plus WebM if needed), `muted playsinline` for autoplay, a `poster` image, `preload="none"` or `"metadata"` below the first screen. A background video over ~5 MB is too heavy for mobile.

## Fonts

- Self-host (or use the framework's font loader, e.g. `next/font`), `woff2` only.
- Only the weights actually used. Three files for one family is a lot; variable fonts count as one.
- `font-display: swap`, and preload only the one or two fonts used above the fold.
- Check for fonts loaded and never used.

## JavaScript and the rest

- **Heavy libraries** for small jobs (a whole animation library for one fade, a full icon pack for 5 icons). Check the bundle: Next.js build output shows per-page size; anything over ~250 KB of JS for a landing page is worth a look.
- **Load late what isn't needed at first:** chat widgets, video players, maps, heavy interactive sections below the fold (dynamic import / `client:visible` in Astro / `loading="lazy"` iframes).
- **Animations** use `transform` and `opacity`, not `width`, `top` or `box-shadow`, and respect `prefers-reduced-motion`.
- **Third-party scripts** (analytics, pixels): load with `defer` / `afterInteractive`; remove ones nobody uses.
- **Client-only rendering** of the whole page (everything inside one `"use client"` at the top) makes the first screen slow and bad for SEO/GEO. Flag it; only fix if it's a small change.

## Measure again

Build, run the same Lighthouse command as pass 0 with `--output-path=./.launch-ready/after-speed.json`, and compare the Performance score and LCP/CLS. Lighthouse scores move ±5 between runs: run twice if a result looks odd. Local scores are a guide; the real ones come from the deployed site (PageSpeed Insights after launch).

Commit: `launch-ready: speed`.
