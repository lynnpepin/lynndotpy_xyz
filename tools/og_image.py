#!/usr/bin/env python3
"""Build the default link-preview (Open Graph) image.

Writes static/img/og-default.svg (fonts embedded) and renders it to
static/img/og-default.jpg (1200x630) via headless Firefox (headless Chromium hangs
here), then ImageMagick for the JPEG.

Usage: python3 tools/og_image.py [path-to-firefox-binary]
"""
import base64
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "static/fonts/atkinson-round"
OUT_SVG = ROOT / "static/img/og-default.svg"
OUT_JPG = ROOT / "static/img/og-default.jpg"
BROWSER = sys.argv[1] if len(sys.argv) > 1 else "/Applications/Firefox.app/Contents/MacOS/firefox"

W, H = 1200, 630

# Flexoki swatches, matching sass/color/lynn-flexoki.scss (light mode)
BG = "#F2F0E5"        # fx-50
PAPER = "#FFFCF0"
BLACK = "#100F0F"
INK_950 = "#1C1B1A"
ORANGE = "#CB6120"    # fx-orange-500
ORANGE_400 = "#DA702C"
CYAN_400 = "#3AA99F"
LINK = "#1C6C66"      # fx-cyan-700, the light-mode link colour


def font_b64(name):
    return base64.b64encode((FONTS / name).read_bytes()).decode()


def embossed(text, x, y, size, weight, fill, d, hi, lo, extra=""):
    """Text with the site's letterpress: a highlight d px below, a shadow d px above."""
    common = f'x="{x}" font-size="{size}" font-weight="{weight}" text-anchor="middle" {extra}'
    return (
        f'<text {common} y="{y - d}" fill="{INK_950}" fill-opacity="{lo}">{text}</text>\n'
        f'<text {common} y="{y + d}" fill="{PAPER}" fill-opacity="{hi}">{text}</text>\n'
        f'<text {common} y="{y}" fill="{fill}">{text}</text>\n'
    )


svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<style>
@font-face {{ font-family: "Atkinson Round"; font-weight: 400;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Regular.woff2")}) format("woff2"); }}
@font-face {{ font-family: "Atkinson Round"; font-weight: 700;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Bold.woff2")}) format("woff2"); }}
text {{ font-family: "Atkinson Round", sans-serif; }}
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
{embossed("lynndotpy.dev", W / 2, 290, 136, 700, ORANGE, 3, .95, .32)}
{embossed("archive about projects career", W / 2, 390, 46, 700, LINK, 2, .74, .11, 'word-spacing="38"')}
{embossed("(lynn pepin&#8217;s personal site)", W / 2, 470, 42, 400, BLACK, 2, .5, .05)}
</svg>
"""

OUT_SVG.write_text(svg)

with tempfile.TemporaryDirectory() as tmp:
    png = pathlib.Path(tmp) / "og.png"
    subprocess.run([
        BROWSER, "--headless", "--no-remote", "--profile", tmp,
        f"--window-size={W},{H}", "--screenshot", str(png), OUT_SVG.as_uri(),
    ], check=True, capture_output=True, timeout=120)
    # Low compression: quality 95, no chroma subsampling.
    subprocess.run([
        "magick", str(png), "-strip", "-sampling-factor", "4:4:4",
        "-quality", "95", str(OUT_JPG),
    ], check=True)

print(OUT_SVG)
print(OUT_JPG)
