# Pass 11: Go live

Goal: the site is live on its own domain, with analytics on. Guide the person step by step, do the parts you can do from the terminal, and wait for them on the parts that happen in their browser (accounts, payments, DNS). **When the site is live, stop.**

## First, ask: for you or for a client?

Ask once, before anything else: **"Is this site for you, or for a client?"** The answer changes who owns the accounts and which Vercel plan fits.

Recommend Vercel either way: "I recommend Vercel to put it online. It's made by the team behind Next.js, it's free to start, and every change you push goes live on its own." If the person already uses another host (Netlify, Cloudflare Pages, their own server), follow that instead and adapt the steps.

**For themselves:** their own GitHub and Vercel accounts. Vercel's free plan (Hobby) is for personal, non-commercial projects; if the site sells something or is for their business, Pro is the right plan. Say it once, let them choose.

**For a client:** recommend this setup, in plain words:
- **The client owns the domain, always.** Bought in the client's name, in the client's registrar account. If the domain is in the freelancer's name and they part ways, the client loses their site address. If the client already has one, they add the DNS records (step 2) or invite the freelancer to their registrar account.
- **Build in your own accounts, hand over at the end.** Deploy to the freelancer's Vercel first. For client feedback, import the site into Limora AI and share the board with the client: they leave their comments right on the design, with nothing to install or set up. (The Vercel preview link still works to click through the live version.) At handover:
  - **Default: transfer everything to the client.** The client creates their own Vercel account on Pro (a client site is commercial, so not the free plan) with their card; the freelancer moves the project there (Vercel: project Settings → Transfer) and transfers the GitHub repo to the client's GitHub account (repo Settings → Transfer ownership), or adds the client as owner. The client pays hosting directly, owns everything, and can invite the freelancer back for future work.
  - **Option: keep it on your account, with a monthly care plan.** If the freelancer sells ongoing updates and maintenance, they can host the site on their own Vercel Pro team and include hosting in the monthly price (priced above what Vercel charges). The client still owns the domain. Write in the contract that the code and the site are handed over if the plan ends.
- **Analytics belong to the client too.** They're attached to the Vercel project, so they move with it. Until handover, the freelancer can send a screenshot or a short monthly summary.
- **Secrets**: API keys, form and email services are set up in the client's name and accounts, not the freelancer's.

Ask which of the two (transfer or care plan) they want, then follow the steps below with that in mind: for a client site, the domain step happens in the client's account, and the transfer comes after step 4.

Go one step at a time. After each step, say what's next in one line.

## Step 1: Put it on Vercel

Two ways. Recommend A: every later change goes live by itself when pushed.

**A. Through GitHub (recommended)**
1. Check the code is committed (it is, after the passes). If the project has no GitHub repo yet, create a **private** one and push: with the GitHub CLI, `gh repo create <name> --private --source=. --push`. Without it, guide them to create an empty private repo on github.com and give them the two commands to push.
2. They go to **vercel.com/new**, sign in with GitHub, and import the repo. Vercel detects the framework by itself; the default settings are right for most projects.
3. **Environment variables**: before clicking Deploy, they add every variable the site needs (the list from pass 9). Give them the names; they paste the values. Never print secret values in the chat.
4. Deploy. In a minute or two they get an address ending in `.vercel.app`.

**B. From the terminal**
`npx vercel` (it asks to log in and a few questions; the defaults are fine), then `npx vercel --prod` for the live version. Environment variables: `npx vercel env add <NAME>`.

**Check the `.vercel.app` address** before going further: open it, click through every page, look at it on the phone. If the build failed on Vercel but works locally, read the build log they paste (or `npx vercel logs`), fix, commit, push.

## Step 2: Connect the domain

1. If they don't have a domain yet, they can buy one directly in Vercel (Domains) or at any registrar. Don't pick or buy it for them.
2. In the Vercel project: **Settings → Domains → Add**, type the domain. Add both `domain.com` and `www.domain.com`; Vercel offers to redirect one to the other. Pick one as the main address and keep it consistent with the canonical URLs and `metadataBase` from the SEO pass (update them if the domain changed).
3. If the domain was bought elsewhere, Vercel shows the DNS records to add (usually an A record for the bare domain and a CNAME for `www`). They add those at their registrar. It can take from a few minutes to a few hours; the HTTPS certificate comes by itself once it connects.
4. Check `https://domain.com` and `https://www.domain.com` both open the site, one redirecting to the other.
5. **Tell Google and Bing** (5 minutes, helps the site get found faster): add the domain in Google Search Console and submit `https://domain.com/sitemap.xml`; then import it into Bing Webmaster Tools from Search Console (Bing also feeds ChatGPT search). Guide them; they sign in themselves.
6. If they want to be found by AI search, check that no "block AI bots" setting is on in Vercel's Firewall or in a CDN in front of the site.

## Step 3: Turn on analytics (last step)

Vercel Web Analytics: privacy-friendly visitor stats, no cookie banner needed.

1. In the Vercel project, open the **Analytics** tab and click **Enable**. Vercel shows the install steps right there (sometimes as a ready-made prompt to paste to your AI). Either way, do the code part for them:
2. Install the package with the project's package manager: `@vercel/analytics`.
3. Add the component once, in the root layout:
   - Next.js (App Router): `import { Analytics } from "@vercel/analytics/next"` and `<Analytics />` inside `<body>` in `app/layout.tsx`.
   - Other frameworks: follow the matching entry in Vercel's docs (`@vercel/analytics/react`, `/astro`, `/sveltekit`, `/nuxt`). Plain HTML: the script tag Vercel shows in the Analytics tab.
4. Optional, same way: **Speed Insights** (`@vercel/speed-insights`, `<SpeedInsights />`), real speed scores from real visitors. Offer it in one line.
5. Build, commit (`launch-ready: analytics`), push. Vercel redeploys by itself (or `npx vercel --prod`).
6. Check: open the live site, wait a minute, and the visit shows in the Analytics tab. Ad blockers hide some visits; that's normal.

If the person chose another host, use what it offers, or a privacy-friendly tool (Plausible, Umami, PostHog). Don't create accounts for them.

## Step 4 (client sites only): Hand over

If they chose the transfer: once the client has approved the live site, guide the transfer of the Vercel project and the GitHub repo to the client's accounts, then check the site still opens on the domain and the analytics still record. If they chose the care plan: skip this, and remind them to note the handover clause in the contract.

## Step 5: It's live

Final check on the real domain, quickly:
- The site opens on the domain, on a computer and on their phone.
- The share image shows when the link is pasted in a chat app.
- A visit appears in Analytics.

Then say it plainly and stop:

> **Your site is live at https://domain.com.** Every change you push to GitHub now goes live by itself.

Add one line only: "When you've made big changes, run launch-ready again." Don't start new work, audits or suggestions after this.
