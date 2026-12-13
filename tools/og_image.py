#!/usr/bin/env python3
"""Build the link-preview (Open Graph) images.

- Site cards (static/img/og/<name>.jpg):
  default   logo, menu row, and the DEFAULT_SUBTITLE
  archive   "Archive" headline, then the newest posts (date :: title), fading out
  posts     the same, headlined "posts" (for /posts/)
  about     "about lynn" headline, then the start of the about page's text
  projects  "lynn's projects" headline, then a dense PROJECTS list, fading out
  career    "lynn's career" headline, then CAREER_TEXT
- Post cards: every published post becomes static/img/og/posts/<slug>.jpg,
  showing its title, date, tags and the start of its body.

Page and post data comes from a throwaway `zola build` into a temp dir, so slugs,
drafts, dates and tags match the site exactly. templates/partials/open_graph.html
picks up a post's card automatically when the file exists.

Each card is an SVG in tools/og/ with the site's fonts embedded, rendered at
1200x630 with headless Firefox (headless Chromium hangs here), then saved as JPEG
by ImageMagick. A card is only re-rendered when its SVG changed or its JPEG is
missing.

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

MENU = ["archive", "about", "projects", "career"]

DEFAULT_SUBTITLE = "Lynn Pepin’s personal webpage"  # set in italics

# Rich text is a list of (text, style) runs; see STYLES.
SEP = (" ◆ ", "sep")
# "~" marks a hyphenation point (see wrap_rich); real hyphens are break points too.
PROJECTS = [
    ("Demake86", "title"), (", Godot, free ho~mage Metroid~vania", "text"), SEP,
    ("Joeys~Board", "title"), (", sim~ple and pow~er~ful iOS key~board", "text"), SEP,
    ("Reso", "title"), (", graph~i~cal logic-cir~cuit lan~guage and sim~u~la~tor", "text"), SEP,
    ("Cara", "title"), (" dig~i~tal art gal~lery", "text"), SEP,
    ("diy-ssg", "title"), (", static-site gen~er~a~tor script", "text"), SEP,
    ("Apoc~a~lypse Si~rens", "title"), (" FOSS trad~ing card game", "text"), SEP,
    ("Ar~bi~tra~tion opt-out tem~plates", "title"), SEP,
    ("Cel~lu~lar au~tom~a~ta ex~per~i~ments", "title"), (" brain~bow and rgb-life", "text"), SEP,
    ("5095", "title"), (": net~worked par~ti~cle swarm and vi~su~al~iza~tion", "text"), SEP,
    ("Godot sha~der", "title"), (" rolling-log a-la An~i~mal Cross~ing", "text"), SEP,
    ("Open source", "title"), (" con~tri~bu~tions", "text"), SEP,
    ("Cy~ber~se~cu~ri~ty", "title"), (" pre~sen~ta~tions and work~shops", "text"), SEP,
    ("Post~mill", "title"), (" sys~tem ad~min~is~tra~tion and misc con~tri~bu~tions", "text"),
]
CAREER_TEXT = [
    ("A brief accounting of Lynn Pepin’s professional career. Click for my ", "text"),
    ("professional timeline", "title"),
    (", as well as my ", "text"),
    ("academic research and publications", "title"),
    (" in artificial intelligence with applications in cybersecurity, cyber-physical systems, "
     "and connected autonomous vehicles", "text"),
]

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
ITALIC_CSS = f"""@font-face {{ font-family: "Atkinson Round"; font-weight: 400; font-style: italic;
  src: url(data:font/woff2;base64,{font_b64("AtkinsonRound-Italic.woff2")}) format("woff2"); }}"""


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
            # Characters the font lacks (emoji, the diamond) fall back to another font; guess.
            units += self.hmtx[glyph][0] if glyph else self.upm * .7
        return units * size / self.upm


REGULAR = Metrics(FONTS / "AtkinsonRound-Regular.ttf")
BOLD = Metrics(FONTS / "AtkinsonRound-Bold.ttf")
ITALIC = Metrics(FONTS / "AtkinsonRound-Italic.ttf")

# style -> (metrics, font-weight, fill)
STYLES = {
    "text": (REGULAR, 400, BLACK),
    "strong": (BOLD, 700, BLACK),
    "title": (BOLD, 700, LINK),
    "sep": (REGULAR, 400, SOFT),
}


def wrap(text, metrics, size, max_lines, width=TEXT_W):
    """Greedy word wrap; if the text doesn't fit, the last line ends in an ellipsis."""
    words = text.split()
    lines, line = [], ""
    for word in words:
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


def wrap_rich(runs, size, max_lines, width=TEXT_W):
    """Word-wrap styled runs. Returns (spans, is_last) per line, where spans is a
    list of (text, style) and is_last marks the final line of the text.

    Pieces not preceded by whitespace (like the comma after a bold title) stay
    on the same line as the piece before them. A word may also break after a
    real hyphen, or at a "~" (a hand-placed hyphenation point, shown as "-" when
    the line breaks there and dropped otherwise). Lines past max_lines are dropped.
    """
    # Split into pieces: (text, style, space_before)
    pieces = []
    trailing_space = True  # whitespace at the end of the previous run carries over
    for text, style in runs:
        for m in re.finditer(r"(\s*)(\S+)", text):
            pieces.append((m.group(2), style, bool(m.group(1)) or trailing_space))
            trailing_space = False
        trailing_space = trailing_space or (text[-1:].isspace())
    # Group glued pieces into unbreakable units
    units = []
    for piece in pieces:
        if piece[2] or not units:
            units.append([piece])
        else:
            units[-1].append(piece)

    def unit_width(unit, leading_space):
        w = 0
        for i, (text, style, space) in enumerate(unit):
            metrics = STYLES[style][0]
            if space and (i or leading_space):
                w += metrics.width(" ", size)
            w += metrics.width(text.replace("~", ""), size)
        return w

    def split_unit(unit, room, leading_space):
        """Break unit at its last hyphenation point that fits in room, or None."""
        best = None
        for i, (text, style, space) in enumerate(unit):
            for j in range(1, len(text)):
                if text[j - 1] == "~":
                    head, tail = text[:j - 1] + "-", text[j:]
                elif text[j - 1] == "-":
                    head, tail = text[:j], text[j:]
                else:
                    continue
                if len(head.replace("~", "").rstrip("-")) < 2 or len(tail.replace("~", "")) < 2:
                    continue
                prefix = unit[:i] + [(head, style, space)]
                if unit_width(prefix, leading_space) <= room:
                    best = (prefix, [(tail, style, False)] + unit[i + 1:])
        return best

    lines, line, line_w = [], [], 0
    for unit in units:
        while True:
            w = unit_width(unit, bool(line))
            if not line or line_w + w <= width:
                line.extend(unit)
                line_w += w
                break
            split = split_unit(unit, width - line_w, True)
            if split:
                line.extend(split[0])
                unit = split[1]
            lines.append(line)
            line, line_w = [], 0
    if line:
        lines.append(line)
    # Merge pieces into (text, style) spans, dropping the space at each line start
    out = []
    for n, line in enumerate(lines[:max_lines]):
        spans = []
        for i, (text, style, space) in enumerate(line):
            text = (" " if space and i else "") + text.replace("~", "")
            if spans and spans[-1][1] == style:
                spans[-1] = (spans[-1][0] + text, style)
            else:
                spans.append((text, style))
        out.append((spans, n == len(lines) - 1))
    return out


# --- SVG pieces ---

def embossed(content, y, size, weight, fill, d, hi, lo, extra="", x=X):
    """Text with the site's letterpress: a highlight d px below, a shadow d px above.

    content is the text markup, or a function: content(colored) returns it, and
    colored=False is for the emboss copies, which take a single fill.
    """
    if not callable(content):
        text = content
        content = lambda colored: text  # noqa: E731
    common = f'x="{x}" font-size="{size}" font-weight="{weight}" {extra}'
    return (
        f'<text {common} y="{y - d}" fill="{INK_950}" fill-opacity="{lo}">{content(False)}</text>\n'
        f'<text {common} y="{y + d}" fill="{PAPER}" fill-opacity="{hi}">{content(False)}</text>\n'
        f'<text {common} y="{y}" fill="{fill}">{content(True)}</text>\n'
    )


def rich_line(spans, y, size, justify=False):
    """One line of styled spans, with the body-text letterpress.

    justify stretches the line to the full text width: word spacing takes up the
    slack, and textLength corrects what the (kerning-blind) measuring missed.
    """
    extra = 'xml:space="preserve"'
    if justify:
        natural = sum(STYLES[style][0].width(text, size) for text, style in spans)
        spaces = sum(text.count(" ") for text, _ in spans)
        if spaces:
            extra += (f' word-spacing="{(TEXT_W - natural) / spaces:.2f}"'
                      f' textLength="{TEXT_W}" lengthAdjust="spacing"')

    def content(colored):
        out = []
        for text, style in spans:
            _, weight, fill = STYLES[style]
            fill_attr = f' fill="{fill}"' if colored else ""
            out.append(f'<tspan font-weight="{weight}"{fill_attr}>{html.escape(text)}</tspan>')
        return "".join(out)
    return embossed(content, y, size, 400, BLACK, 2, .5, .05, extra)


def logo(y, size):
    return embossed("lynndotpy.dev", y, size, 700, ORANGE, 3, .95, .32)


def rule(y):
    """The engraved underline under .post-title: a dark groove with a highlight under it."""
    return (f'<rect x="{X}" y="{y}" width="{TEXT_W}" height="2" fill="{INK_950}" fill-opacity=".22"/>\n'
            f'<rect x="{X}" y="{y + 2}" width="{TEXT_W}" height="2" fill="{PAPER}" fill-opacity=".9"/>\n')


def faded(content, top, end=H - 24):
    """Fade content out towards the bottom of the card: fully faded at y=end."""
    return f"""<linearGradient id="fade-g" gradientUnits="userSpaceOnUse" x1="0" y1="{top}" x2="0" y2="{end}">
  <stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
</linearGradient>
<mask id="fade" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
  <rect width="{W}" height="{H}" fill="url(#fade-g)"/>
</mask>
<g mask="url(#fade)">
{content}</g>
"""


def svg_doc(body, italic=False):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<style>
{FONT_CSS}
{ITALIC_CSS if italic else ""}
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


# --- Cards ---

LOGO_Y, LOGO_SIZE = 136, 80      # the small logo on page and post cards
HEAD_Y, HEAD_SIZE, HEAD_STEP = 228, 54, 64
BODY_SIZE, BODY_STEP = 32, 46


def headline(text, y=HEAD_Y):
    """Like .post-title: bold, the accent colour, the heading letterpress."""
    return embossed(html.escape(text), y, HEAD_SIZE, 700, ACCENT, 2, .95, .2)


def default_card():
    def menu(colored):
        return " ".join(f"<tspan>{item}</tspan>" for item in MENU)
    out = [logo(180, 112),
           embossed(menu, 270, 46, 700, LINK, 2, .74, .11, 'word-spacing="38"')]
    for i, line in enumerate(wrap(DEFAULT_SUBTITLE, ITALIC, 40, 3)):
        out.append(embossed(html.escape(line), 350 + i * 54, 40, 400, BLACK, 2, .5, .05,
                            'font-style="italic"'))
    return svg_doc("".join(out), italic=True)


def page_card(title, body):
    """Small logo, a headline with its engraved underline, then body(y) from y on."""
    y = HEAD_Y + 30
    return svg_doc(logo(LOGO_Y, LOGO_SIZE) + headline(title) + rule(y) + body(y + 62))


def list_card(title, rows):
    """Like the archive page's list: red date :: link-coloured title, one per line."""
    size, step = 32, 50

    def body(y):
        date_w = max(REGULAR.width(d, size) for d, _ in rows)
        sep_x = X + date_w + 14
        title_x = sep_x + REGULAR.width("::", size) + 14
        out = []
        for date, post_title in rows:
            if y > H - 30:
                break
            line = wrap(post_title, REGULAR, size, 1, width=W - X - title_x)[0]
            out.append(embossed(html.escape(date), y, size, 400, ACCENT_MUTED, 2, .5, .05,
                                'style="font-variant-numeric: tabular-nums"'))
            out.append(embossed("::", y, size, 400, SOFT, 2, .5, .05, x=sep_x))
            out.append(embossed(html.escape(line), y, size, 400, LINK, 2, .74, .11, x=title_x))
            y += step
        return faded("".join(out), HEAD_Y + 60)
    return page_card(title, body)


def rich_card(title, runs, size, step, fade, justify=False):
    """Rich text under a headline. With fade, it runs off the bottom edge as it fades,
    as if the list kept going. With justify, every line but the last is set flush
    to both margins."""
    def body(y):
        bottom = H + step if fade else H - 30
        lines = wrap_rich(runs, size, max(1, int((bottom - y) // step) + 1))
        out = "".join(rich_line(spans, y + i * step, size, justify and not last)
                      for i, (spans, last) in enumerate(lines))
        return faded(out, HEAD_Y + 60, end=H + 50) if fade else out
    return page_card(title, body)


def text_card(title, text):
    def body(y):
        lines = wrap(text, REGULAR, BODY_SIZE, max(1, int((H - 50 - y) // BODY_STEP) + 1))
        return "".join(embossed(html.escape(line), y + i * BODY_STEP, BODY_SIZE, 400, BLACK, 2, .5, .05)
                       for i, line in enumerate(lines))
    return page_card(title, body)


def post_card(post):
    out = [logo(LOGO_Y, LOGO_SIZE)]

    # Title: like .post-title, up to two lines.
    y = HEAD_Y
    title_lines = wrap(post["title"], BOLD, HEAD_SIZE, 2)
    for i, line in enumerate(title_lines):
        out.append(headline(line, y + i * HEAD_STEP))
    y += (len(title_lines) - 1) * HEAD_STEP

    y += 30
    out.append(rule(y))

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
    room = max(0, min(3, int((H - 56 - y) // BODY_STEP) + 1))
    if room and post["body"]:
        for i, line in enumerate(wrap(post["body"], REGULAR, BODY_SIZE, room)):
            out.append(embossed(html.escape(line), y + i * BODY_STEP, BODY_SIZE, 400, BLACK, 2, .5, .05))
    return svg_doc("".join(out))


# --- Reading pages from a rendered build ---

class PostParser(html.parser.HTMLParser):
    """Pulls the title, date, tags and leading body text out of a rendered page."""
    BLOCKS = {"p", "li", "h2", "h3", "h4", "h5", "h6", "dd", "dt"}
    SKIP = {"pre", "figure", "figcaption", "script", "style", "sup", "table", "nav", "details"}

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


class ListParser(html.parser.HTMLParser):
    """Pulls (date, title) rows out of a page using partials/post_list.html."""

    def __init__(self):
        super().__init__()
        self.rows, self.field = [], None

    def handle_starttag(self, tag, attrs):
        cls = (dict(attrs).get("class") or "").split()
        if tag == "li" and "post-list" in cls:
            self.rows.append(["", ""])
        elif self.rows and "post-date" in cls:
            self.field = 0
        elif self.rows and "post-list-title" in cls:
            self.field = 1

    def handle_endtag(self, tag):
        if tag == "span":
            self.field = None

    def handle_data(self, data):
        if self.field is not None:
            self.rows[-1][self.field] += data


def plain_math(text):
    """KaTeX renders in the browser, so pages hold raw TeX: $O(n \\log n)$ -> O(n log n)."""
    def strip(m):
        return re.sub(r"\\([A-Za-z]+)", r"\1", m.group(1)).replace("{", "").replace("}", "")
    return re.sub(r"\$\$?([^$]+?)\$\$?", strip, text)


def parse_page(path):
    p = PostParser()
    p.feed(path.read_text())
    return p


def read_posts(site):
    posts = {}
    for page in sorted((site / "posts").glob("*/index.html")):
        slug = page.parent.name
        if slug == "page":
            continue
        p = parse_page(page)
        if not p.title:
            continue
        posts[slug] = {
            "title": plain_math(" ".join(p.title.split())),
            "date": p.date.strip(),
            "tags": [t.strip() for t in p.tags if t.strip()],
            "body": plain_math(" ".join(p.blocks))[:1200],
        }
    return posts


def read_archive(site):
    p = ListParser()
    p.feed((site / "archive/index.html").read_text())
    return [(" ".join(d.split()), plain_math(" ".join(t.split()))) for d, t in p.rows[:8]]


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

        archive = read_archive(site)
        about = parse_page(site / "about/index.html")
        cards = {
            "default": default_card(),
            "archive": list_card("Archive", archive),
            "posts": list_card("posts", archive),
            "about": text_card("about lynn", plain_math(" ".join(about.blocks))),
            "projects": rich_card("lynn’s projects", PROJECTS, 34, 50, fade=True, justify=True),
            "career": rich_card("lynn’s career", CAREER_TEXT, 34, 50, fade=False),
        }
        jobs = [(SVG_DIR / f"{n}.svg", JPG_DIR / f"{n}.jpg", svg) for n, svg in cards.items()]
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
