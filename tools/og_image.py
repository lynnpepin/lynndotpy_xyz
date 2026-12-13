#!/usr/bin/env python3
"""Build the link-preview (Open Graph) images.

For each card in CARDS, writes tools/og/<name>.svg (fonts embedded) and renders it
to static/img/og/<name>.jpg (1200x630) via headless Firefox (headless Chromium
hangs here), then ImageMagick for the JPEG.

Usage: python3 tools/og_image.py [path-to-firefox-binary]
"""
import base64
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "static/fonts/atkinson-round"
SVG_DIR = ROOT / "tools/og"
JPG_DIR = ROOT / "static/img/og"
BROWSER = sys.argv[1] if len(sys.argv) > 1 else "/Applications/Firefox.app/Contents/MacOS/firefox"

# name -> (highlighted menu item or None, subtitle)
CARDS = {
    "default": (None, "(Lynn Pepin&#8217;s personal webpage)"),
    "archive": ("archive", "(All my posts)"),
    "about": ("about", "(About Lynn)"),
    "projects": ("projects", "(Videogames, iOS keyboards, art, and more, oh my)"),
    "career": ("career", "(Software and AI research and all that jazz)"),
}
MENU = ["archive", "about", "projects", "career"]

W, H = 1200, 630
X = 80  # left margin; everything is top-left aligned

# Flexoki swatches, matching sass/color/lynn-flexoki.scss (light mode)
BG = "#F2F0E5"        # fx-50
PAPER = "#FFFCF0"
BLACK = "#100F0F"
INK_950 = "#1C1B1A"
ORANGE = "#CB6120"    # fx-orange-500
ORANGE_400 = "#DA702C"
CYAN_400 = "#3AA99F"
LINK = "#1C6C66"      # fx-cyan-700, the light-mode link colour
LINK_HOVER = "#AF3029"  # fx-red-600, the light-mode link hover colour


def font_b64(name):
    return base64.b64encode((FONTS / name).read_bytes()).decode()


FONT_CSS = f"""@font-face {{ font-family: "Atkinson Round"; font-weight: 400;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Regular.woff2")}) format("woff2"); }}
@font-face {{ font-family: "Atkinson Round"; font-weight: 700;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Bold.woff2")}) format("woff2"); }}
text {{ font-family: "Atkinson Round", sans-serif; }}"""


def embossed(content, y, size, weight, fill, d, hi, lo, extra=""):
    """Text with the site's letterpress: a highlight d px below, a shadow d px above.

    content(colored) returns the text markup; colored=False is for the emboss
    copies, which take a single fill.
    """
    common = f'x="{X}" font-size="{size}" font-weight="{weight}" {extra}'
    return (
        f'<text {common} y="{y - d}" fill="{INK_950}" fill-opacity="{lo}">{content(False)}</text>\n'
        f'<text {common} y="{y + d}" fill="{PAPER}" fill-opacity="{hi}">{content(False)}</text>\n'
        f'<text {common} y="{y}" fill="{fill}">{content(True)}</text>\n'
    )


def menu(active):
    def content(colored):
        parts = []
        for item in MENU:
            fill = f' fill="{LINK_HOVER}"' if colored and item == active else ""
            parts.append(f"<tspan{fill}>{item}</tspan>")
        return " ".join(parts)
    return content


def card(active, subtitle):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<style>
{FONT_CSS}
</style>
<!-- The page background: two soft glows, orange top-left and cyan bottom-right -->
<radialGradient id="glow1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse"
  gradientTransform="translate(0 0) scale({W * .6} {H * .4})">
  <stop offset="0" stop-color="{ORANGE_400}" stop-opacity=".16"/>
  <stop offset=".7" stop-color="{ORANGE_400}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="glow2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse"
  gradientTransform="translate({W} {H}) scale({W * .6} {H * .4})">
  <stop offset="0" stop-color="{CYAN_400}" stop-opacity=".14"/>
  <stop offset=".7" stop-color="{CYAN_400}" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#glow1)"/>
<rect width="{W}" height="{H}" fill="url(#glow2)"/>
{embossed(lambda c: "lynndotpy.dev", 200, 136, 700, ORANGE, 3, .95, .32)}
{embossed(menu(active), 300, 46, 700, LINK, 2, .74, .11, 'word-spacing="38"')}
{embossed(lambda c: subtitle, 380, 42, 400, BLACK, 2, .5, .05)}
</svg>
"""


SVG_DIR.mkdir(exist_ok=True)
JPG_DIR.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for name, (active, subtitle) in CARDS.items():
        svg = SVG_DIR / f"{name}.svg"
        jpg = JPG_DIR / f"{name}.jpg"
        png = pathlib.Path(tmp) / f"{name}.png"
        svg.write_text(card(active, subtitle))
        subprocess.run([
            BROWSER, "--headless", "--no-remote", "--profile", tmp,
            f"--window-size={W},{H}", "--screenshot", str(png), svg.as_uri(),
        ], check=True, capture_output=True, timeout=120)
        # Low compression: quality 95, no chroma subsampling.
        subprocess.run([
            "magick", str(png), "-strip", "-sampling-factor", "4:4:4",
            "-quality", "95", str(jpg),
        ], check=True)
        print(jpg)
