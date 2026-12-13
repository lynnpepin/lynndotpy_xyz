#!/usr/bin/env python3
"""Build the link-preview (Open Graph) images.

- Site cards: each entry in CARDS becomes tools/og/<name>.svg -> static/img/og/<name>.jpg.
- Post cards: every published post becomes tools/og/posts/<slug>.svg ->
  static/img/og/posts/<slug>.jpg, showing its title, date, tags and the start of
  its body. Post data comes from a throwaway `zola build` into a temp dir, so
  slugs, drafts, dates and tags match the site exactly. templates/partials/
  open_graph.html picks up a post's card automatically when the file exists.

SVGs embed the site's fonts and are rendered at 1200x630 with headless Firefox
(headless Chromium hangs here), then saved as JPEG by ImageMagick. A card is only
re-rendered when its SVG changed or its JPEG is missing.

Run it before `zola build` (update_and_push.sh does). Needs: zola, Firefox, ImageMagick, fontTools.
Usage: python3 tools/og_image.py [path-to-firefox-binary]
"""
import base64
import html
import html.parser
import pathlib
import re
import subprocess
import sys
import tempfile

from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "static/fonts/atkinson-round"
SVG_DIR = ROOT / "tools/og"
JPG_DIR = ROOT / "static/img/og"
BROWSER = sys.argv[1] if len(sys.argv) > 1 else "/Applications/Firefox.app/Contents/MacOS/firefox"

# name -> (highlighted menu item or None, subtitle)
CARDS = {
    "default": (None, "Lynn Pepin’s personal webpage"),
    "archive": ("archive", "All my posts"),
    "about": ("about", "About Lynn"),
    "projects": ("projects", "Videogames, iOS keyboards, art, and more, oh my"),
    "career": ("career", "Software and AI research and all that jazz"),
}
MENU = ["archive", "about", "projects", "career"]

W, H = 1200, 630
X = 80              # left margin; everything is top-left aligned
TEXT_W = W - 2 * X  # widest a line of text may be

# Flexoki swatches, matching sass/color/lynn-flexoki.scss (light mode)
BG = "#F2F0E5"           # fx-50
PAPER = "#FFFCF0"
BLACK = "#100F0F"
INK_950 = "#1C1B1A"
SOFT = "#575653"         # fx-700, --color-soft (tags)
ORANGE = "#CB6120"       # fx-orange-500 (logo text)
ORANGE_400 = "#DA702C"
CYAN_400 = "#3AA99F"
LINK = "#1C6C66"         # fx-cyan-700, --link
ACCENT = "#AF3029"       # fx-red-600, --accent (post titles) and --link-hover
ACCENT_MUTED = "#942822"  # fx-red-700, --accent-muted (dates)


def font_b64(name):
    return base64.b64encode((FONTS / name).read_bytes()).decode()


FONT_CSS = f"""@font-face {{ font-family: "Atkinson Round"; font-weight: 400;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Regular.woff2")}) format("woff2"); }}
@font-face {{ font-family: "Atkinson Round"; font-weight: 700;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Bold.woff2")}) format("woff2"); }}
text {{ font-family: "Atkinson Round", sans-serif; }}"""


# --- Text measuring and wrapping (advance widths from the full .ttf builds) ---

class Metrics:
    def __init__(self, path):
        font = TTFont(path)
        self.cmap = font.getBestCmap()
        self.hmtx = font["hmtx"]
        self.upm = font["head"].unitsPerEm

    def width(self, text, size):
        units = 0
        for ch in text:
            glyph = self.cmap.get(ord(ch))
            # Characters the font lacks (emoji etc.) fall back to another font; guess.
            units += self.hmtx[glyph][0] if glyph else self.upm * .6
        return units * size / self.upm


REGULAR = Metrics(FONTS / "AtkinsonRound-Regular.ttf")
BOLD = Metrics(FONTS / "AtkinsonRound-Bold.ttf")


def wrap(text, metrics, size, max_lines, width=TEXT_W):
    """Greedy word wrap; if the text doesn't fit, the last line ends in an ellipsis."""
    words = text.split()
    lines, line = [], ""
    for i, word in enumerate(words):
        candidate = f"{line} {word}".strip()
        if metrics.width(candidate, size) <= width:
            line = candidate
            continue
        if line:
            lines.append(line)
        line = word
        if len(lines) == max_lines:
            break
    else:
        if line:
            lines.append(line)
        return lines
    # Overflowed: trim the last line until it fits with an ellipsis.
    lines = lines[:max_lines]
    last = lines[-1]
    while last and metrics.width(last + "…", size) > width:
        last = last[:-1]
    lines[-1] = last.rstrip(" ,;:.-–—") + "…"
    return lines


# --- SVG pieces ---

def embossed(content, y, size, weight, fill, d, hi, lo, extra=""):
    """Text with the site's letterpress: a highlight d px below, a shadow d px above.

    content is the text markup, or a function: content(colored) returns it, and
    colored=False is for the emboss copies, which take a single fill.
    """
    if not callable(content):
        text = content
        content = lambda colored: text  # noqa: E731
    common = f'x="{X}" font-size="{size}" font-weight="{weight}" {extra}'
    return (
        f'<text {common} y="{y - d}" fill="{INK_950}" fill-opacity="{lo}">{content(False)}</text>\n'
        f'<text {common} y="{y + d}" fill="{PAPER}" fill-opacity="{hi}">{content(False)}</text>\n'
        f'<text {common} y="{y}" fill="{fill}">{content(True)}</text>\n'
    )


def logo(y, size):
    return embossed("lynndotpy.dev", y, size, 700, ORANGE, 3, .95, .32)


def svg_doc(body):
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
{body}</svg>
"""


def site_card(active, subtitle):
    def menu(colored):
        parts = []
        for item in MENU:
            fill = f' fill="{ACCENT}"' if colored and item == active else ""
            parts.append(f"<tspan{fill}>{item}</tspan>")
        return " ".join(parts)
    return svg_doc(
        logo(180, 112)
        + embossed(menu, 270, 46, 700, LINK, 2, .74, .11, 'word-spacing="38"')
        + embossed(html.escape(subtitle), 350, 42, 400, BLACK, 2, .5, .05)
    )


def post_card(post):
    out = [logo(136, 80)]

    # Title: like .post-title, bold in the accent colour with the heading letterpress.
    y = 228
    title_lines = wrap(post["title"], BOLD, 54, 2)
    for i, line in enumerate(title_lines):
        out.append(embossed(html.escape(line), y + i * 64, 54, 700, ACCENT, 2, .95, .2))
    y += (len(title_lines) - 1) * 64

    # The title's engraved underline: a dark groove with a highlight under it.
    y += 30
    out.append(f'<rect x="{X}" y="{y}" width="{TEXT_W}" height="2" fill="{INK_950}" fill-opacity=".22"/>\n'
               f'<rect x="{X}" y="{y + 2}" width="{TEXT_W}" height="2" fill="{PAPER}" fill-opacity=".9"/>\n')

    # Meta: date in --accent-muted, then ":: tags: #a #b" in --color-soft.
    y += 50
    date = post["date"]
    tags = ""
    if post["tags"]:
        room = TEXT_W - REGULAR.width(date + " :: tags: ", 28)
        kept = []
        for tag in post["tags"]:
            if REGULAR.width(" ".join(kept + [tag, "…"]), 28) > room:
                kept.append("…")
                break
            kept.append(tag)
        tags = " :: tags: " + " ".join(kept)

    def meta(colored):
        d = f'<tspan fill="{ACCENT_MUTED}">' if colored else "<tspan>"
        t = f'<tspan fill="{SOFT}">' if colored else "<tspan>"
        return f"{d}{html.escape(date)}</tspan>{t}{html.escape(tags)}</tspan>"
    out.append(embossed(meta, y, 28, 400, SOFT, 1.5, .85, .12, 'xml:space="preserve"'))

    # Body: the start of the post, up to 3 lines, as much as fits above the bottom margin.
    y += 64
    room = max(0, min(3, int((H - 56 - y) // 46) + 1))
    if room and post["body"]:
        for i, line in enumerate(wrap(post["body"], REGULAR, 32, room)):
            out.append(embossed(html.escape(line), y + i * 46, 32, 400, BLACK, 2, .5, .05))
    return svg_doc("".join(out))


# --- Reading posts from a rendered build ---

class PostParser(html.parser.HTMLParser):
    """Pulls the title, date, tags and leading body text out of a rendered post page."""
    BLOCKS = {"p", "li", "h2", "h3", "h4", "h5", "h6", "dd", "dt"}
    SKIP = {"pre", "figure", "figcaption", "script", "style", "sup", "table", "nav"}

    def __init__(self):
        super().__init__()
        self.field = None         # "title" | "date" | "tag" while inside one
        self.title = self.date = ""
        self.tags = []
        self.content_depth = 0    # div depth inside .post-content, 0 = outside
        self.skip_depth = 0
        self.blocks, self.block = [], None

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        if self.content_depth:
            if tag == "div":
                self.content_depth += 1
            if tag in self.SKIP:
                self.skip_depth += 1
            elif tag in self.BLOCKS and self.block is None:
                self.block = []
        elif tag == "div" and "post-content" in cls.split():
            self.content_depth = 1
        elif tag == "h1" and "post-title" in cls:
            self.field = "title"
        elif tag == "span" and "post-date" in cls:
            self.field = "date"
        elif tag == "a" and "post-tag" in cls:
            self.field = "tag"
            self.tags.append("")

    def handle_endtag(self, tag):
        if self.content_depth:
            if tag in self.SKIP and self.skip_depth:
                self.skip_depth -= 1
            elif tag in self.BLOCKS and self.block is not None and not self.skip_depth:
                text = " ".join("".join(self.block).split())
                if text:
                    self.blocks.append(text)
                self.block = None
            if tag == "div":
                self.content_depth -= 1
        elif tag in ("h1", "span", "a"):
            self.field = None

    def handle_data(self, data):
        if self.content_depth:
            if self.block is not None and not self.skip_depth:
                self.block.append(data)
        elif self.field == "title":
            self.title += data
        elif self.field == "date":
            self.date += data
        elif self.field == "tag":
            self.tags[-1] += data


def plain_math(text):
    """KaTeX renders in the browser, so pages hold raw TeX: $O(n \\log n)$ -> O(n log n)."""
    def strip(m):
        return re.sub(r"\\([A-Za-z]+)", r"\1", m.group(1)).replace("{", "").replace("}", "")
    return re.sub(r"\$\$?([^$]+?)\$\$?", strip, text)


def read_posts(site):
    posts = {}
    for page in sorted((site / "posts").glob("*/index.html")):
        slug = page.parent.name
        if slug == "page":
            continue
        p = PostParser()
        p.feed(page.read_text())
        if not p.title:
            continue
        posts[slug] = {
            "title": plain_math(" ".join(p.title.split())),
            "date": p.date.strip(),
            "tags": [t.strip() for t in p.tags if t.strip()],
            "body": plain_math(" ".join(p.blocks))[:1200],
        }
    return posts


# --- Rendering ---

def render(svg_path, jpg_path, svg, profile):
    """Write the SVG and render it to JPEG, unless nothing changed."""
    if jpg_path.exists() and svg_path.exists() and svg_path.read_text() == svg:
        return False
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    jpg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg)
    png = pathlib.Path(profile) / "shot.png"
    subprocess.run([
        BROWSER, "--headless", "--no-remote", "--profile", profile,
        f"--window-size={W},{H}", "--screenshot", str(png), svg_path.as_uri(),
    ], check=True, capture_output=True, timeout=120)
    # Low compression: quality 95, no chroma subsampling.
    subprocess.run([
        "magick", str(png), "-strip", "-sampling-factor", "4:4:4",
        "-quality", "95", str(jpg_path),
    ], check=True)
    return True


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        site = tmp / "site"
        subprocess.run(["zola", "build", "--output-dir", str(site)], cwd=ROOT,
                       check=True, capture_output=True)
        profile = tmp / "profile"
        profile.mkdir()

        jobs = [(SVG_DIR / f"{n}.svg", JPG_DIR / f"{n}.jpg", site_card(*c)) for n, c in CARDS.items()]
        posts = read_posts(site)
        jobs += [(SVG_DIR / "posts" / f"{s}.svg", JPG_DIR / "posts" / f"{s}.jpg", post_card(p))
                 for s, p in posts.items()]

        done = 0
        for svg_path, jpg_path, svg in jobs:
            if render(svg_path, jpg_path, svg, str(profile)):
                done += 1
                print("rendered", jpg_path.relative_to(ROOT))

        # Drop cards for posts that no longer exist (renamed, deleted, made drafts).
        for old in (JPG_DIR / "posts").glob("*.jpg"):
            if old.stem not in posts:
                old.unlink()
                (SVG_DIR / "posts" / f"{old.stem}.svg").unlink(missing_ok=True)
                print("removed", old.relative_to(ROOT))
        print(f"{done} rendered, {len(jobs) - done} unchanged")


if __name__ == "__main__":
    main()
