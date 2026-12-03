# Pass 3: Mobile

Goal: on a phone, the site feels made for the phone, not like a desktop page squeezed down. Two parts: **layout** (does everything fit and read well at phone width) and **feel** (the small platform fixes that remove the "website in a browser" tells).

## Part A: Layout at phone and tablet width

Check every section at **375px** (small phone), **390-430px** (current phones) and **768-1024px** (tablet, portrait and landscape). If you can drive a browser, resize and screenshot; otherwise read the CSS/classes section by section.

- **No sideways scroll.** Nothing wider than the screen: big images, long words or URLs, wide tables, fixed widths (`w-[1200px]`), negative margins, decorative elements poking out. A quick test in the browser console: `[...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)`. Elements meant to bleed off the edge are fine if a parent clips them (`overflow-x: clip` on the section, not on `body`).
- **Readable text.** Body text at least 16px on phones; nothing under 12px. Headlines scale down (use `clamp()` or responsive sizes) and don't break into one word per line.
- **Tap targets** at least 44×44px, with space between them. Watch nav links, footer links, icon buttons, carousel arrows, toggles.
- **Stacking order makes sense.** When columns stack, the picture usually goes above or below its text consistently, and the most important thing comes first.
- **Navigation works:** the menu opens and closes, links close it, it doesn't scroll the page behind it, the CTA is reachable.
- **Sticky and fixed elements** don't cover content or the CTA, and don't take a third of the screen.
- **Hover-only content** has a tap or always-visible equivalent (anything revealed on hover is invisible on a phone).
- **Tablet** isn't forgotten: two-column layouts at 768px often have cramped text or awkward gaps.

## Part B: Feel native on a phone

Each fix is a line or two. Apply where the reason applies.

| What the visitor sees | Fix |
|---|---|
| A button stays in its hover state after being tapped | Put hover styles inside `@media (hover: hover) and (pointer: fine)`. Tailwind v4's `hover:` already does this; v3 needs `future.hoverOnlyWhenSupported`. Touch users get feedback from `:active` instead. |
| A grey or blue flash on tap | `html { -webkit-tap-highlight-color: transparent; }`, then make sure every tappable thing has its own `:active` style. |
| The first screen is cut off, or a bottom button hides under the browser bar | `100vh` is the height with the browser bar hidden. Use `min-height: 100svh` for heroes (stable, never cut off) and `height: 100dvh` for app shells and drawers (follows the bar). Never `dvh` on a marketing hero: it jumps while scrolling. |
| The page zooms in when tapping a form field | iPhones zoom into inputs under 16px. Set `input, textarea, select { font-size: 16px }` (or only under `@media (pointer: coarse)`). Never fix it with `maximum-scale=1` or `user-scalable=no`: blocking zoom fails accessibility. While there, set the right keyboard: `type="email"`, `type="tel"`, `inputmode="numeric"` / `"decimal"`, `autocapitalize="none"` on codes and usernames, `enterkeyhint="send"` / `"search"` / `"done"`. |
| Taps feel slow | `touch-action: manipulation` on buttons and links (removes the double-tap-zoom wait), and press feedback on `:active` (100-160ms, ease-out, e.g. `scale(0.97)`), not on click. |
| Pulling down refreshes the page inside an app-like screen | `overscroll-behavior: none` on `html, body` only for app-like pages; `overscroll-behavior: contain` on inner scroll areas (drawers, menus, chat lists). Leave normal scrolling pages alone: pull-to-refresh is fine there. |
| Content hides under the notch, or the home bar covers a bottom bar | Add `viewport-fit=cover` to the viewport meta, then pad fixed headers, bottom bars, sheets and toasts with `env(safe-area-inset-top/bottom, 0px)`. Without the meta tag those values are always 0. |
| Long-pressing a button selects its label | `user-select: none; -webkit-user-select: none; -webkit-touch-callout: none;` on buttons, tabs, chips and drag handles only. Never on `body`: people copy text. |
| A horizontal carousel makes the page jitter up and down | `touch-action: pan-y` on the carousel (it handles horizontal, the browser keeps vertical). For a native-scroll carousel, prefer `scroll-snap-type: x mandatory` + `scroll-snap-align: start`. |
| The phone's status bar is the wrong colour | One `theme-color` per scheme, matching the colour at the very top of the page (the header, not the brand colour). In Next.js: the `viewport` export's `themeColor: [{ media: '(prefers-color-scheme: light)', color }, { media: '(prefers-color-scheme: dark)', color }]`. If the site has its own theme toggle, update the tag on toggle. |
| Text grows in landscape | `html { -webkit-text-size-adjust: 100%; }` |

The baseline, if the site has none of it yet:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
```

```css
html {
  -webkit-tap-highlight-color: transparent;
  -webkit-text-size-adjust: 100%;
}
input, textarea, select { font-size: 16px; }
button, a, [role="button"] { touch-action: manipulation; }
button, [role="button"] { user-select: none; -webkit-user-select: none; }
```

## Never

- `user-scalable=no` or `maximum-scale=1`.
- Detecting phones by screen width or user agent to change behaviour. Use `(hover)` and `(pointer)` media queries: iPads have trackpads, laptops have touchscreens.
- A `touchmove` listener with `preventDefault()` to stop scrolling.
- Saying it's fixed because it looks right in the desktop browser's device mode. Sticky hover, the tap flash, the browser bar, input zoom, safe areas and the keyboard **only show on a real phone**.

## Finish

Build. Commit: `launch-ready: mobile`. Then tell the person what to check on their own phone, as a short list: open the site on the phone (same Wi-Fi: run the dev server with `--hostname 0.0.0.0` and open the computer's local IP, or use the deployed preview), tap the main buttons, open the menu, fill a form field, swipe the carousel, try landscape.
