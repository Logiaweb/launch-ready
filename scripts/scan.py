#!/usr/bin/env python3
"""launch-ready scan: a read-only inventory of a website project.

Usage: python3 scan.py [project_dir]

Prints a Markdown report: framework, git state, leftover files and test pages,
heavy images, placeholder text, dead links, debug code, SEO/GEO files present,
and mobile red flags. Changes nothing. Standard library only.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {
    "node_modules", ".git", ".next", ".nuxt", ".svelte-kit", ".astro", ".vercel",
    ".netlify", ".turbo", ".cache", ".output", "dist", "build", "out", "coverage",
    ".launch-ready", "_archive", ".gstack", ".idea", ".vscode",
}
CODE_EXT = {".tsx", ".ts", ".jsx", ".js", ".mjs", ".astro", ".svelte", ".vue",
            ".html", ".md", ".mdx", ".css", ".scss", ".json"}
TEXT_EXT = {".tsx", ".jsx", ".astro", ".svelte", ".vue", ".html", ".md", ".mdx", ".ts", ".js"}
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".svg", ".bmp", ".tif", ".tiff"}
VIDEO_EXT = {".mp4", ".mov", ".webm", ".m4v"}
HEAVY_IMG = 300 * 1024
HEAVY_VIDEO = 5 * 1024 * 1024

PLACEHOLDER_PATTERNS = [
    (r"lorem ipsum", "lorem ipsum"),
    (r"\bdolor sit amet\b", "lorem ipsum"),
    (r"\bplaceholder\b", "'placeholder'"),
    (r"\bto confirm\b", "'to confirm'"),
    (r"\b(TODO|FIXME|TBD|XXX)\b", "TODO/TBD"),
    (r"\bsample (quote|name|text|data|logo)s?\b", "sample content"),
    (r"\b(john|jane) (doe|smith)\b", "fake name"),
    (r"\bacme\b", "fake company (Acme)"),
    (r"example\.(com|org)", "example.com"),
    (r"\b(your|my)(company|domain|site|brand)\.(com|io|co)\b", "placeholder domain"),
    (r"(hello|info|contact|support)@(yourcompany|company|domain|example)\.", "placeholder email"),
    (r"\(?555\)?[ -.]\d{3,4}", "555 phone number"),
    (r"\b(your|company) (name|headline|tagline) here\b", "fill-in text"),
    (r"\bcoming soon\b", "'coming soon'"),
]
DEAD_LINK_PATTERNS = [
    (r"""href\s*=\s*["'{]\s*["']?#["']?\s*[}"']""", 'href="#"'),
    (r"""href\s*=\s*["']\s*["']""", "empty href"),
    (r"""href\s*=\s*["']javascript:void""", "javascript:void link"),
    (r"""href\s*=\s*["']https?://(www\.)?(instagram|twitter|x|linkedin|facebook|tiktok|youtube|github|dribbble|behance|threads)\.(com|net)/?["']""", "social link to the platform home page"),
    (r"""action\s*=\s*["']#?["']""", "form with no action"),
]
DEBUG_PATTERNS = [(r"console\.log\(", "console.log"), (r"\bdebugger;", "debugger")]
LEFTOVER_NAME = re.compile(
    r"(^|[-_.\s])(variations?|variants?|tests?|old|drafts?|copy|backup|bak|playground|demos?|scratch|tmp|temp|"
    r"sandbox|wip|unused|archive|v\d+)($|[-_.\s])", re.I)
STARTER_FILES = {"vercel.svg", "next.svg", "file.svg", "globe.svg", "window.svg", "vite.svg", "react.svg", "astro.svg"}


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".") or d in (".well-known",)]
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            yield Path(dirpath) / f


def read(p):
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def detect_framework(root):
    pkg = root / "package.json"
    deps = {}
    if pkg.exists():
        try:
            data = json.loads(read(pkg))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        except Exception:
            pass
    for name, label in (("next", "Next.js"), ("astro", "Astro"), ("@sveltejs/kit", "SvelteKit"),
                        ("nuxt", "Nuxt"), ("@remix-run/react", "Remix"), ("gatsby", "Gatsby"),
                        ("vite", "Vite")):
        if name in deps:
            return label, deps.get(name, ""), deps
    if (root / "index.html").exists():
        return "Plain HTML", "", deps
    return "Unknown", "", deps


def package_manager(root):
    for f, pm in (("pnpm-lock.yaml", "pnpm"), ("yarn.lock", "yarn"), ("bun.lockb", "bun"), ("bun.lock", "bun"), ("package-lock.json", "npm")):
        if (root / f).exists():
            return pm
    return "npm"


def git_state(root):
    try:
        inside = subprocess.run(["git", "-C", str(root), "rev-parse", "--is-inside-work-tree"],
                                capture_output=True, text=True, timeout=10)
        if inside.returncode != 0:
            return "Not a git repo: pass 0 will create one before any change."
        st = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], capture_output=True, text=True, timeout=10)
        n = len([l for l in st.stdout.splitlines() if l.strip()])
        last = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cr: %s"], capture_output=True, text=True, timeout=10)
        last_txt = last.stdout.strip() or "no commits yet"
        if n:
            return f"Git repo, **{n} uncommitted changes** (last commit {last_txt}). Pass 0 commits them first."
        return f"Git repo, everything committed (last commit {last_txt})."
    except Exception as e:
        return f"Could not read git state ({e})."


def find_routes(root, framework):
    """Return public route files whose path looks like a leftover."""
    hits = []
    candidates = []
    if framework == "Next.js":
        for base in (root / "app", root / "src" / "app"):
            if base.exists():
                for p in walk(base):
                    if p.name in ("page.tsx", "page.jsx", "page.js", "page.ts", "page.mdx"):
                        candidates.append((p, "/" + "/".join(
                            s for s in p.parent.relative_to(base).parts
                            if not (s.startswith("(") and s.endswith(")")))))
        for base in (root / "pages", root / "src" / "pages"):
            if base.exists():
                for p in walk(base):
                    if p.suffix in (".tsx", ".jsx", ".js", ".ts", ".mdx") and not p.name.startswith("_") and "api" not in p.parts:
                        candidates.append((p, "/" + str(p.relative_to(base).with_suffix("")).replace("index", "").rstrip("/")))
    elif framework in ("Astro", "SvelteKit", "Nuxt", "Remix", "Gatsby"):
        for base in (root / "src" / "pages", root / "src" / "routes", root / "pages", root / "app" / "routes"):
            if base.exists():
                for p in walk(base):
                    candidates.append((p, "/" + str(p.relative_to(base).with_suffix(""))))
    else:
        for p in walk(root):
            if p.suffix == ".html" and "public" not in p.parts:
                candidates.append((p, "/" + str(p.relative_to(root))))
    for p, route in candidates:
        if any(LEFTOVER_NAME.search(part) for part in route.strip("/").split("/") if part):
            hits.append((route or "/", p))
    return hits, [r for _, r in candidates]


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.exists():
        print(f"Folder not found: {root}")
        sys.exit(1)

    framework, version, deps = detect_framework(root)
    all_files = list(walk(root))
    leftover_dirs = {p.name for p in root.iterdir() if p.is_dir() and p.name not in SKIP_DIRS and LEFTOVER_NAME.search(p.name)}
    files = [p for p in all_files if not (len(p.relative_to(root).parts) > 1 and p.relative_to(root).parts[0] in leftover_dirs)]
    rel = lambda p: str(p.relative_to(root))

    out = [f"# launch-ready scan: {root.name}", ""]
    out.append(f"- **Framework:** {framework} {version}".rstrip())
    out.append(f"- **Package manager:** {package_manager(root)}")
    out.append(f"- **Git:** {git_state(root)}")
    out.append(f"- **Files scanned:** {len(files)} (skipping node_modules, build output, .git"
               + (f", and leftover folders {', '.join(sorted(leftover_dirs))}" if leftover_dirs else "") + ")")
    out.append("")

    # 1. Clean
    out.append("## 1. Clean the workspace")
    leftover_routes, all_routes = find_routes(root, framework)
    if all_routes:
        out.append(f"Public pages found: {', '.join(sorted(set(all_routes))[:40])}")
    if leftover_routes:
        out.append("**Pages that look like tests or variations (public once deployed):**")
        for route, p in leftover_routes:
            out.append(f"- `{route}` ({rel(p)})")
    leftovers = []
    top_level = [p for p in root.iterdir() if p.name not in SKIP_DIRS]
    for p in top_level:
        if p.is_dir() and LEFTOVER_NAME.search(p.name):
            leftovers.append(f"`{p.name}/` (folder)")
        elif p.is_file() and (p.suffix.lower() in IMG_EXT | VIDEO_EXT | {".zip", ".fig", ".psd", ".sketch"}):
            leftovers.append(f"`{p.name}` ({human(p.stat().st_size)}) at the project root")
    for p in all_files:
        if p.name == ".DS_Store":
            leftovers.append(f"`{rel(p)}`")
        elif p.name in STARTER_FILES and "public" in p.parts:
            leftovers.append(f"`{rel(p)}` (framework starter file)")
    readme = root / "README.md"
    if readme.exists() and re.search(r"bootstrapped with|create-next-app|create-vite|Getting Started", read(readme), re.I):
        leftovers.append("`README.md` is the framework's default")
    if leftovers:
        out.append("**Leftover files:**")
        out += [f"- {l}" for l in leftovers[:40]]
        if len(leftovers) > 40:
            out.append(f"- ...and {len(leftovers) - 40} more")
    if not leftover_routes and not leftovers:
        out.append("Nothing obvious. Pass 1 still checks for unused components, images and packages (`npx knip`).")
    out.append("")

    # 2. Placeholders + dead links
    out.append("## 2. Placeholders and dead links")
    found = []
    dead = []
    debug = []
    src_files = [p for p in files if p.suffix in TEXT_EXT and p.suffix != ".md" and p.name not in ("package.json",)
                 and not p.name.endswith((".d.ts", ".config.ts", ".config.js", ".config.mjs"))
                 and p.name.upper() not in ("README.MD", "CHANGELOG.MD", "LICENSE.MD", "AGENTS.MD", "CLAUDE.MD")]
    for p in src_files:
        text = read(p)
        if not text:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            stripped = line.strip()
            if stripped.startswith(("import ", "export {", "//", "/*", "*", "{/*")):
                continue
            for pat, label in PLACEHOLDER_PATTERNS:
                if re.search(pat, low if pat.islower() else line, re.I):
                    if label == "'placeholder'" and (re.search(r"placeholder\s*=|::?placeholder|placeholder:", line)
                                                    or re.search(r"\bPlaceholder(Text)?\b", line) and not re.search(r"placeholder", line.replace("Placeholder", ""), re.I)):
                        continue  # input placeholder attributes, CSS, or a component name
                    found.append((label, rel(p), i, line.strip()[:110]))
                    break
            for pat, label in DEAD_LINK_PATTERNS:
                if re.search(pat, line, re.I):
                    dead.append((label, rel(p), i, line.strip()[:110]))
            if p.suffix not in (".md", ".mdx"):
                for pat, label in DEBUG_PATTERNS:
                    if re.search(pat, line):
                        debug.append((label, rel(p), i))
    has_placeholder_doc = [rel(p) for p in files if re.match(r"(placeholders?|to-?confirm)\.md$", p.name, re.I)]
    if has_placeholder_doc:
        out.append(f"Placeholder list in the project: {', '.join(has_placeholder_doc)} (read it, check every item).")
    if found:
        out.append(f"**Placeholder text ({len(found)}):**")
        for label, f, i, line in found[:40]:
            out.append(f"- {label}: `{f}:{i}` - {line}")
        if len(found) > 40:
            out.append(f"- ...and {len(found) - 40} more")
    if dead:
        out.append(f"**Dead or suspicious links ({len(dead)}):**")
        for label, f, i, line in dead[:30]:
            out.append(f"- {label}: `{f}:{i}` - {line}")
    if debug:
        out.append(f"**Debug code ({len(debug)}):** " + ", ".join(f"`{f}:{i}`" for _, f, i in debug[:20]))
    if not (found or dead or debug or has_placeholder_doc):
        out.append("No placeholder patterns found. Still read every section: fake testimonials and invented stats don't match a pattern.")
    out.append("Reminder: testimonials, logos, stats and prices are only real if the person supplied them.")
    out.append("")

    # 3. Mobile
    out.append("## 3. Mobile red flags")
    css_like = [p for p in files if p.suffix in CODE_EXT and p.suffix != ".json"]
    all_text = {p: read(p) for p in css_like}
    joined = "\n".join(all_text.values())
    flags = []
    if re.search(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b|userScalable:\s*false|maximumScale:\s*1\b", joined):
        flags.append("Zoom is blocked (`user-scalable=no` / `maximum-scale=1`): accessibility failure, remove it.")
    vh = [(rel(p), t.count("100vh") + len(re.findall(r"\bh-screen\b|\bmin-h-screen\b", t))) for p, t in all_text.items()]
    vh = [(f, n) for f, n in vh if n]
    if vh:
        flags.append("`100vh` / `h-screen` used (cut off by the phone's browser bar; use svh/dvh): " + ", ".join(f"`{f}` ({n})" for f, n in vh[:10]))
    if "tap-highlight-color" not in joined:
        flags.append("No `-webkit-tap-highlight-color`: taps flash grey/blue on phones.")
    if "viewport-fit" not in joined and "viewportFit" not in joined:
        flags.append("No `viewport-fit=cover`: safe areas (notch, home bar) aren't handled.")
    if "themeColor" not in joined and "theme-color" not in joined:
        flags.append("No `theme-color`: the phone's status bar won't match the site.")
    if "touch-action" not in joined and "touch-manipulation" not in joined:
        flags.append("No `touch-action: manipulation` on controls: taps can feel slow.")
    tiny = len(re.findall(r"text-\[(?:[0-9]|1[01])px\]|font-size:\s*(?:[0-9]|1[01])px", joined))
    if tiny:
        flags.append(f"{tiny} places with text under 12px.")
    wide = re.findall(r"(?:w|min-w)-\[(?:1[0-9]{3}|[5-9][0-9]{2})px\]", joined)
    if wide:
        flags.append(f"Fixed widths that can overflow a phone: {', '.join(sorted(set(wide))[:8])}")
    out += [f"- {f}" for f in flags] or ["- No code-level red flags. Still check every section at 375px and on a real phone."]
    out.append("")

    # 4. Speed
    out.append("## 4. Speed: heavy files")
    media = [(p, p.stat().st_size) for p in files if p.suffix.lower() in IMG_EXT | VIDEO_EXT]
    heavy = sorted([(p, s) for p, s in media
                    if (p.suffix.lower() in VIDEO_EXT and s > HEAVY_VIDEO) or (p.suffix.lower() in IMG_EXT and s > HEAVY_IMG)],
                   key=lambda x: -x[1])
    shipped = [m for m in media if "public" in m[0].parts or "static" in m[0].parts or "assets" in m[0].parts or "src" in m[0].parts]
    total = sum(s for _, s in shipped)
    out.append(f"Images and videos the site can ship: {len(shipped)} files, {human(total)} in total.")
    legacy = [p for p, _ in shipped if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff")]
    if legacy:
        out.append(f"{len(legacy)} are PNG/JPG/GIF (WebP/AVIF is usually 3-10x smaller).")
    if heavy:
        out.append(f"**Heavy files ({len(heavy)}, images over 300 KB, videos over 5 MB):**")
        for p, s in heavy[:25]:
            out.append(f"- `{rel(p)}` {human(s)}")
        if len(heavy) > 25:
            out.append(f"- ...and {len(heavy) - 25} more")
    font_files = [p for p in files if p.suffix.lower() in (".woff2", ".woff", ".ttf", ".otf")]
    if font_files:
        non_woff2 = [p for p in font_files if p.suffix.lower() != ".woff2"]
        out.append(f"Font files: {len(font_files)}" + (f" ({len(non_woff2)} not woff2: {', '.join(rel(p) for p in non_woff2[:5])})" if non_woff2 else ""))
    if framework == "Next.js":
        raw_img = sum(len(re.findall(r"<img\b", t)) for p, t in all_text.items() if p.suffix in (".tsx", ".jsx"))
        if raw_img:
            out.append(f"{raw_img} raw `<img>` tags in components (consider `next/image`).")
    out.append("")

    # 5-7. SEO / share / GEO
    out.append("## 5-7. SEO, share image, AI search")
    def exists(*paths):
        return next((p for p in paths if (root / p).exists()), None)
    app = "src/app" if (root / "src" / "app").exists() else "app"
    checks = [
        ("robots", exists("public/robots.txt", f"{app}/robots.ts", f"{app}/robots.js", "robots.txt", "static/robots.txt")),
        ("sitemap", exists("public/sitemap.xml", f"{app}/sitemap.ts", f"{app}/sitemap.js", "sitemap.xml", "static/sitemap.xml")
         or ("@astrojs/sitemap" in deps and "@astrojs/sitemap") or ("next-sitemap" in deps and "next-sitemap")),
        ("llms.txt", exists("public/llms.txt", "llms.txt", "static/llms.txt", f"{app}/llms.txt/route.ts")),
        ("404 page", exists(f"{app}/not-found.tsx", f"{app}/not-found.jsx", f"{app}/not-found.js", "src/pages/404.astro", "pages/404.tsx", "src/pages/404.tsx", "404.html", "public/404.html", "src/routes/+error.svelte")),
        ("favicon / icon", exists(f"{app}/icon.svg", f"{app}/icon.png", f"{app}/favicon.ico", "public/favicon.ico", "public/favicon.svg", "favicon.ico", "static/favicon.png", "public/icon.svg")),
        ("Apple touch icon", exists(f"{app}/apple-icon.png", "public/apple-touch-icon.png", "apple-touch-icon.png", "static/apple-touch-icon.png")),
        ("web manifest", exists(f"{app}/manifest.ts", f"{app}/manifest.json", "public/manifest.json", "public/site.webmanifest", "site.webmanifest")),
        ("share image", exists(f"{app}/opengraph-image.tsx", f"{app}/opengraph-image.png", f"{app}/opengraph-image.jpg", "public/og.png", "public/og.jpg", "public/og-image.png", "public/opengraph-image.png")
         or (re.search(r"og:image|openGraph\s*:\s*{[^}]*images", joined) and "set in metadata")),
    ]
    for label, where in checks:
        out.append(f"- {'Yes' if where else '**Missing**'}: {label}" + (f" (`{where}`)" if where and where is not True else ""))
    meta_bits = [
        ("page titles", re.search(r"<title>|title\s*:\s*[{'\"`]|title:\s*{", joined)),
        ("meta descriptions", re.search(r"name=[\"']description|description\s*:\s*['\"`]", joined)),
        ("metadataBase / absolute URLs", re.search(r"metadataBase|og:url|<link rel=[\"']canonical", joined)),
        ("canonical URLs", re.search(r"canonical", joined)),
        ("Open Graph tags", re.search(r"openGraph|og:title", joined)),
        ("Twitter card", re.search(r"twitter\s*:\s*{|twitter:card", joined)),
        ("structured data (JSON-LD)", re.search(r"application/ld\+json", joined)),
        ("FAQ schema", re.search(r"FAQPage", joined)),
        ("html lang", re.search(r"<html[^>]*\blang=", joined)),
    ]
    for label, ok in meta_bits:
        out.append(f"- {'Yes' if ok else '**Missing**'}: {label}")
    robots = next((root / p for p in ("public/robots.txt", "robots.txt", "static/robots.txt") if (root / p).exists()), None)
    if robots:
        rt = read(robots)
        if re.search(r"User-agent:\s*\*\s*\n\s*Disallow:\s*/\s*$", rt, re.M):
            out.append("- **robots.txt blocks the whole site** (`Disallow: /`).")
        blocked_ai = re.findall(r"User-agent:\s*(GPTBot|ClaudeBot|PerplexityBot|OAI-SearchBot|Claude-SearchBot|Google-Extended|CCBot)\s*\n\s*Disallow:\s*/\s*$", rt, re.M | re.I)
        if blocked_ai:
            out.append(f"- robots.txt blocks AI crawlers: {', '.join(blocked_ai)}")
    h1 = sum(len(re.findall(r"<h1\b", t)) for t in all_text.values())
    out.append(f"- `<h1>` tags in the code: {h1}" + (" (check there's exactly one per page)" if h1 != 1 else ""))
    use_client_pages = [rel(p) for p, t in all_text.items() if p.name.startswith("page.") and re.match(r"\s*['\"]use client['\"]", t)]
    if use_client_pages:
        out.append(f"- Pages rendered only in the browser (`\"use client\"` at the top, bad for SEO and AI search): {', '.join(use_client_pages)}")
    out.append("")

    # 8. Accessibility quick flags
    out.append("## 8. Accessibility quick flags")
    a11y = []
    imgs_no_alt = sum(len(re.findall(r"<(?:img|Image)\b(?![^>]*\balt=)[^>]*>", t, re.S)) for t in all_text.values())
    if imgs_no_alt:
        a11y.append(f"{imgs_no_alt} images without an `alt` attribute.")
    outline_none = len(re.findall(r"outline:\s*none|outline-none", joined))
    focus_visible = len(re.findall(r"focus-visible", joined))
    if outline_none and not focus_visible:
        a11y.append(f"Focus outlines removed ({outline_none}x) with no `focus-visible` replacement.")
    if "prefers-reduced-motion" not in joined and "motion-reduce" not in joined and "useReducedMotion" not in joined and "MotionConfig" not in joined:
        a11y.append("Nothing respects `prefers-reduced-motion`.")
    if not re.search(r"skip to (main )?content|skip-link|#main-content|href=[\"']#main", joined, re.I):
        a11y.append("No 'Skip to content' link.")
    out += [f"- {a}" for a in a11y] or ["- No quick flags. Run the Lighthouse audit and the keyboard test anyway."]
    out.append("")

    # 9. Launch
    out.append("## 9. Launch basics")
    gi = read(root / ".gitignore")
    if ".env" not in gi:
        out.append("- **`.env` is not in `.gitignore`.**")
    env_files = [rel(p) for p in root.iterdir() if p.name.startswith(".env")] if root.exists() else []
    if env_files:
        out.append(f"- Environment files: {', '.join(env_files)} (the host needs these variables).")
    secret_hits = []
    for p, t in all_text.items():
        if p.suffix == ".md":
            continue
        for m in re.finditer(r"(sk-[A-Za-z0-9_-]{20,}|sk_live_[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|eyJ[A-Za-z0-9_-]{30,}\.[A-Za-z0-9_-]{20,})", t):
            secret_hits.append(rel(p))
            break
    if secret_hits:
        out.append(f"- **Possible API keys in the code:** {', '.join(secret_hits[:10])}")
    analytics = [n for n in ("@vercel/analytics", "posthog-js", "plausible", "@plausible", "umami", "@next/third-parties", "react-ga4", "mixpanel") if any(n in d for d in deps)] \
        or [n for n in ("plausible.io", "gtag(", "googletagmanager", "umami", "posthog") if n in joined]
    out.append(f"- Analytics: {', '.join(analytics) if analytics else '**none found**'}")
    forms = sum(len(re.findall(r"<form\b", t)) for t in all_text.values())
    if forms:
        out.append(f"- {forms} forms: check each one sends somewhere real.")
    legal = [r for r in all_routes if re.search(r"privacy|terms|legal|imprint|cookies", r, re.I)]
    out.append(f"- Legal pages: {', '.join(legal) if legal else '**none found**'}")
    out.append("")
    out.append("_Read-only scan. Confirm each finding in the file before changing anything._")
    print("\n".join(out))


if __name__ == "__main__":
    main()
