# Pass 5: SEO

Goal: Google understands every page, shows it well in results, and can crawl the whole site.

Before writing anything, find the facts in the project: the site's name, what it is, who it's for, the domain (ask if not in the code or docs). Use the site's own copy for titles and descriptions; don't invent claims.

## Per page

- **Title**: unique, about 50-60 characters, most important words first. Home page: `Brand: what it does for whom` or similar. Other pages: `Page topic | Brand`. Next.js: a `title.template` in the root layout's `metadata`.
- **Meta description**: unique, about 140-160 characters, says what the page offers in plain words, ideally with a reason to click. Not a list of keywords.
- **One `h1`** per page that says what the page is about, then `h2`/`h3` in order (no skipping levels for styling: style with classes instead). Section eyebrows and decorative text are not headings.
- **Canonical URL** on every page (Next.js: `alternates.canonical`, with `metadataBase` set in the root layout).
- **Language**: `<html lang="...">` matches the content.
- **Image alt text**: describes what the image shows and why it's there, in a few words. Decorative images get `alt=""`. Don't stuff keywords.
- **Link text** says where it goes ("See pricing", not "Click here").

## Site-wide

- **`robots.txt`**: allows crawling, points to the sitemap. Make sure it isn't blocking everything (a leftover `Disallow: /` from a staging setup is common). Next.js: `app/robots.ts`.
- **`sitemap.xml`** with every public page (not test pages, not login). Next.js: `app/sitemap.ts`.
- **Pages that shouldn't be found** (login, sign-up stubs, thank-you pages) get `noindex`.
- **404 page** that looks like the site and links back home. Next.js: `app/not-found.tsx`.
- **Favicon and app icons**: a favicon (SVG + 32px fallback or `.ico`), an Apple touch icon (180×180 PNG), and a web manifest with 192px and 512px icons if the site could be added to a home screen. Next.js: `app/icon.svg` / `app/apple-icon.png` / `app/manifest.ts`. Replace the framework's default icon.
- **Structured data (JSON-LD)**: at least `Organization` (or `Person` for a portfolio) and `WebSite` on the home page with the real name, URL, logo and social profiles. Add `Product`/`SoftwareApplication` with offers **only if the prices are real** (check pass 2). The GEO pass adds `FAQPage`. Validate the JSON is well-formed.
- **Redirects**: one version of the domain (with or without `www`) redirects to the other. Usually set in the host (Vercel/Netlify), note it for the launch pass.

## Content checks

- The home page says, in text (not only in images or animations), what the product is, who it's for and what to do next.
- Important text isn't hidden inside images, canvases or only rendered after JavaScript runs.
- No duplicate pages with the same content at two URLs.

Commit: `launch-ready: SEO`.
