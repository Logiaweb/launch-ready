#!/usr/bin/env python3
"""Apply the Logiaweb look to an HTML page so it works offline and inside claude.ai artifacts.

Usage: python3 brand.py path/to/page.html

Replaces the text LOGIAWEB_STYLE (put it inside the page's <style>) with the brand CSS and the
fonts (Inter Tight, Instrument Serif Italic), and adds the "Made by Logiaweb" footer before </body> if it isn't there.
"""
import base64
import pathlib
import sys

assets = pathlib.Path(__file__).resolve().parent.parent / "assets"
FOOT = '<footer class="lw-foot">Made by <a href="https://logiaweb.net" target="_blank" rel="noopener">Logiaweb</a></footer>'


def brand(html: str) -> str:
    css = (assets / "logiaweb.css").read_text(encoding="utf-8")
    font = base64.b64encode((assets / "InterTight.woff2").read_bytes()).decode("ascii")
    serif = base64.b64encode((assets / "InstrumentSerif-Italic.woff2").read_bytes()).decode("ascii")
    css = css.replace("LW_FONT_SRC", "data:font/woff2;base64," + font).replace("LW_SERIF_SRC", "data:font/woff2;base64," + serif)
    if "LOGIAWEB_STYLE" in html:
        html = html.replace("LOGIAWEB_STYLE", css)
    else:
        html = html.replace("</head>", "<style>" + css + "</style></head>", 1)
    if 'class="lw-foot"' not in html:
        html = html.replace("</body>", FOOT + "</body>", 1) if "</body>" in html else html + FOOT
    return html


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    page = pathlib.Path(sys.argv[1])
    page.write_text(brand(page.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Styled {page}")
