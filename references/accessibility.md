# Pass 8: Accessibility

Goal: anyone can use the site, including with a keyboard, a screen reader, low vision or motion sensitivity. It also helps SEO and is a legal requirement in more and more places.

Use the Lighthouse accessibility audit as a starting point, then check by hand: Lighthouse catches maybe a third of real problems.

## Check and fix

- **Contrast.** Body text at least 4.5:1 against its background, large text (24px+, or 19px+ bold) and icons/borders that carry meaning at least 3:1. Check **both light and dark mode** if the site has both, and text on top of images. Common misses: grey helper text, text on brand-coloured buttons, placeholder text in inputs. Fix with the smallest colour change that passes, using the site's existing palette when possible.
- **Keyboard.** Press Tab from the top of the page to the bottom: every link, button, menu, carousel and form field is reachable, in a logical order, and you can always see where you are. Escape closes menus and dialogs, and focus goes back to what opened them.
- **Visible focus.** Never `outline: none` without a replacement. Use `:focus-visible` with a clear ring in the site's style.
- **Names for controls.** Icon-only buttons (menu, close, arrows, social icons, theme toggle) have an `aria-label`. Links that open a new tab say so or show an icon with a label.
- **Forms.** Every field has a real `<label>` (placeholder text is not a label), errors are written in text next to the field, and required fields are marked.
- **Images.** Meaningful images have alt text; decorative ones `alt=""` (shared with the SEO pass).
- **Motion.** Animations, auto-playing videos and carousels respect `prefers-reduced-motion` (stop or simplify). Anything that moves on its own for more than 5 seconds can be paused. No flashing.
- **Structure.** One `h1`, headings in order, a `<main>`, `<nav>`, `<header>`, `<footer>`, and a "Skip to content" link as the first focusable element.
- **Zoom.** The page works zoomed to 200% (no clipped text, no overlapping).
- **Language** set on `<html>`.

Commit: `launch-ready: accessibility`.
