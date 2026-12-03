# Pass 7: GEO (being found by AI search)

Goal: when someone asks ChatGPT, Claude, Perplexity or Google's AI answers about this kind of product, the AI can read the site, understand exactly what it is, and quote or recommend it correctly.

AI assistants read pages like a fast, literal reader: they need the facts in plain text, stated clearly, on a page they're allowed to fetch. Most of GEO is making the site easy to quote.

## Let the AI in

- **`robots.txt`** doesn't block AI crawlers. The main ones: `GPTBot`, `OAI-SearchBot`, `ChatGPT-User` (OpenAI), `ClaudeBot`, `Claude-User`, `Claude-SearchBot` (Anthropic), `PerplexityBot`, `Perplexity-User`, `Google-Extended` (Gemini training; Google's AI answers use the normal `Googlebot`), `Applebot-Extended`, `CCBot`. If `robots.txt` allows `*` and doesn't name them, they're allowed: you don't have to list them. Only add explicit rules if the person wants to block training but allow search (ask; default is allow everything).
- **Content is in the HTML.** AI crawlers mostly don't run JavaScript. If the main copy only appears after JavaScript (a fully client-rendered page), the AI sees an empty page. Check by fetching the page's raw HTML (`curl -s http://localhost:3000 | grep -i "<the hero headline>"`). If the text isn't there, flag it as the top GEO problem.
- Host-level bot protection (Cloudflare "block AI bots", etc.) is outside the code: put it on the launch checklist.

## Make it easy to quote

Read the home page as if you knew nothing. Within the first screen of text, can you answer:
1. **What is it?** (one sentence, in plain words: "Seal holds your client's payment before you start and releases it when they approve.")
2. **Who is it for?**
3. **What does it cost / how do I start?**
4. **Why this one** (what makes it different)?

If any answer is missing or hidden in clever headline copy, don't rewrite the design copy: **suggest** one plain sentence for the person to approve, and add it where it fits (the subtitle, the meta description, an About/FAQ entry).

Then:
- **FAQ section** with real questions people ask before buying, answered in 1-3 plain sentences each. Use only facts from the project; questions without a known answer go on the "Needs you" list. Add `FAQPage` JSON-LD that matches the visible FAQ word for word.
- **Clear names.** The product name, the company and the founder are written the same way everywhere, and match the `Organization` schema and social profiles (`sameAs`).
- **Specific beats vague.** "Payouts in 2 business days" is quotable; "lightning-fast payouts" isn't. Point out vague claims that would be stronger as facts, but only the person can supply the fact.
- **Dates and freshness**: if there's a blog or changelog, pages show a published/updated date.

## `llms.txt`

A plain Markdown file at `/llms.txt` that summarises the site for AI tools: name, one-paragraph description, then sections of links to the key pages, each with a one-line note. Keep it short and factual, from the site's own copy.

```markdown
# Seal

> Seal holds a client's payment in escrow before a freelancer starts, and releases it when the client approves the work.

## Pages
- [Home](https://seal.example/): what Seal is, how it works, pricing
- [Pricing](https://seal.example/#pricing): plans for freelancers, teams and clients
- [FAQ](https://seal.example/#faq): payouts, disputes, where the money is held
```

Next.js: `public/llms.txt`. It's a young convention, cheap to add; don't oversell what it does.

## Check

- Fetch the home page HTML without JavaScript and confirm the headline, the one-sentence description and the FAQ are in it.
- Validate the JSON-LD parses.
- After launch, the person can ask ChatGPT/Perplexity "What is <brand>?" to see what it says (it takes weeks for new sites to show up).

Commit: `launch-ready: GEO`.
