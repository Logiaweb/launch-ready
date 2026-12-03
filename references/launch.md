# Pass 9: Launch basics

Goal: nothing embarrassing or broken on day one. (Hosting, domain and analytics come in pass 11.)

## Check in the code

- **Build passes** with no errors and no warnings worth fixing (type errors, missing keys in lists, hydration warnings).
- **Console is clean** on every page: no errors, no 404s for images/fonts, no failed requests. Open each page with the browser's console, or read the dev server log.
- **Every link works.** Internal links go to real pages or sections; external links open the right profile (Instagram profile, not instagram.com); `mailto:` addresses are real.
- **Forms** send somewhere real (an email service, a form tool, a database), show a success message and an error message. If a form has nowhere to send, it goes on the "Needs you" list (or is hidden in pass 2).
- **Secrets.** No API keys or tokens in the code that ships to the browser (anything in client components, or `NEXT_PUBLIC_*` that shouldn't be public). `.env*` is in `.gitignore`. Tell the person which environment variables the host needs.
- **Legal.** A privacy policy if the site collects anything (forms, analytics with cookies, sign-ups); terms if it sells something. Don't write legal text: if missing or placeholder, it's on the "Needs you" list. A cookie banner is only needed with cookie-based analytics or ads in places like the EU; cookieless analytics avoid it.
- **Favicon, share image, 404**: done in earlier passes; confirm they render.
- **Dark mode** (if the site has one): every section, image and mock-up looks right in both.

## Note for pass 11

Write down for the go-live pass: the environment variables the host needs (names only), and the domain the canonical URLs / `metadataBase` point to.

Commit: `launch-ready: launch basics`.
