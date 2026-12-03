# Pass 2: Placeholder hunt

Goal: nothing on the live site pretends to be real when it isn't. An AI-built first draft always fills gaps with believable fakes: quotes from people who don't exist, round-number stats, sample prices, logos of made-up companies. Visitors can't tell they're fake, which is exactly the problem.

## Find

Start from the scan's "Placeholder text" and "Dead links" sections, then read every section of the page yourself. Look for:

- **Fake social proof.** Testimonials, names, roles, company logos, star ratings, "trusted by 10,000+ teams", user counts, review counts. Ask: did the person give you this, or did the AI write it? If there's no source in the project's docs, treat it as fake.
- **Made-up numbers.** Stats, percentages, "saves 10 hours a week", uptime, response times.
- **Prices and plan features** that weren't decided by the person.
- **Filler text:** lorem ipsum, "Your headline here", "Company name", "Sample", "Example", "Coming soon" with nothing behind it, `TODO`, `TBD`, "to confirm".
- **Fake contact details:** `example.com`, `hello@yourcompany.com`, `555` phone numbers, addresses.
- **Dead ends:** links to `#` or nowhere, buttons with no action, forms that don't send anywhere, social icons that link to the platform's home page instead of a profile, "Read more" to a missing page.
- **Stock or AI people** shown as customers or team members.
- **Legal pages** with generic or placeholder text.
- **Empty product mock-ups** (an empty phone or tablet frame, a grey box "screenshot").

If the project has a placeholder list (`PLACEHOLDERS.md`, a "to confirm" doc), read it and check every item is still accurate.

## Act

Don't fix content by inventing better content. For each item, pick one:

- **Remove** it when the section works without it (a stats row with made-up stats, a logo wall of fake companies). Ask before removing a whole section.
- **Hide** it until it's real: wrap the section so it doesn't render (a simple `const SHOW_TESTIMONIALS = false`), so the person can switch it back on when they have real content.
- **Fix the link** when the real destination is obvious from the project (the pricing button should go to `#pricing`, the logo to `/`). If it isn't obvious, it goes on the "Needs you" list.
- **Leave it and list it** when the person wants to keep it for now (for a demo or a course). Then make sure it's on the "Needs you" list with the file and line.

Ask the person once, with the full list grouped by type, and a recommended action per item. Then apply.

Commit: `launch-ready: placeholders`.

## The "Needs you" list

Everything that needs a real answer from the person goes here and into the final report: what it is, where it is (file + section), and what you need from them ("3 real quotes from clients, with name and role").
