"""Make "Atkinson Round" (and "Atkinson Round Mono"): Atkinson Hyperlegible Next / Mono
with rounded corners and terminals.

Rounds outlines by morphological opening (erode by r, dilate by r with round joins).
Per glyph, r shrinks until the glyph keeps its original piece/hole count.
Sources (OFL 1.1): https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblenext
                  https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblemono
Needs: pip install fonttools brotli pyclipper

usage: python roundfont.py SRC_VARIABLE_TTF WEIGHT RADIUS STYLE_NAME OUT_STEM [FAMILY]
  e.g. python roundfont.py "AtkinsonHyperlegibleNext[wght].ttf" 400 24 Regular AtkinsonRound-Regular
       python roundfont.py "AtkinsonHyperlegibleMono[wght].ttf" 400 24 Regular \
           AtkinsonRoundMono-Regular "Atkinson Round Mono"
       (site uses r=24 for 400 / Italic, r=30 for 700 / Bold Italic, for both families)
"""
import sys
import pyclipper
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.basePen import BasePen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools import subset

SCALE = 16  # clipper integer precision
FAMILY = "Atkinson Round"


class FlattenPen(BasePen):
    def __init__(self, glyphset, step=6):
        super().__init__(glyphset)
        self.contours, self.cur, self.step = [], None, step

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _n(self, *pts):
        import math
        d = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
        return max(2, int(d / self.step))

    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        n = self._n(p0, p1, p2)
        for i in range(1, n + 1):
            t = i / n
            mt = 1 - t
            self.cur.append((mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0],
                             mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]))

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        n = self._n(p0, p1, p2, p3)
        for i in range(1, n + 1):
            t = i / n
            mt = 1 - t
            a, b, c, d = mt ** 3, 3 * mt * mt * t, 3 * mt * t * t, t ** 3
            self.cur.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))

    def _closePath(self):
        if self.cur and len(self.cur) > 2:
            self.contours.append(self.cur)
        self.cur = None

    _endPath = _closePath


def round_glyph(contours, r):
    paths = [[(round(x * SCALE), round(y * SCALE)) for x, y in c] for c in contours]
    # normalise overlapping/self-intersecting contours with nonzero fill
    pc = pyclipper.Pyclipper()
    pc.AddPaths(paths, pyclipper.PT_SUBJECT, True)
    paths = pc.Execute(pyclipper.CT_UNION, pyclipper.PFT_NONZERO, pyclipper.PFT_NONZERO)
    # never let rounding split a stroke: shrink the radius until the number of
    # outer pieces and holes matches the original glyph
    def sig(ps):
        o = sum(1 for p in ps if pyclipper.Orientation(p))
        return o, len(ps) - o
    want = sig(paths)
    while r > 4:
        out = _open(paths, r)
        if sig(out[0]) == want:
            return out[1]
        r -= 2
    return _open(paths, 0)[1]


def _open(paths, r):
    rr = r * SCALE
    if rr == 0:
        opened = paths
        return opened, [[(round(x / SCALE), round(y / SCALE)) for x, y in reversed(p)] for p in opened]
    co = pyclipper.PyclipperOffset(arc_tolerance=0.15 * SCALE)
    co.AddPaths(paths, pyclipper.JT_ROUND, pyclipper.ET_CLOSEDPOLYGON)
    eroded = co.Execute(-rr)
    co = pyclipper.PyclipperOffset(arc_tolerance=0.15 * SCALE)
    co.AddPaths(eroded, pyclipper.JT_ROUND, pyclipper.ET_CLOSEDPOLYGON)
    opened = co.Execute(rr)
    cleaned = [p for p in pyclipper.CleanPolygons(opened, 0.3 * SCALE) if len(p) >= 3]
    # TrueType wants outer contours clockwise; clipper gives them CCW (y-up)
    out = [[(round(x / SCALE), round(y / SCALE)) for x, y in reversed(p)] for p in cleaned]
    return cleaned, out


def main(src, weight, radius, style, out_stem, family=FAMILY):
    source = TTFont(src)["name"].getDebugName(1)
    font = TTFont(src)
    font = instancer.instantiateVariableFont(font, {"wght": float(weight)}, updateFontNames=False)
    gs = font.getGlyphSet()
    glyf, hmtx = font["glyf"], font["hmtx"]
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.isComposite() or g.numberOfContours == 0:
            continue
        pen = FlattenPen(gs)
        gs[name].draw(pen)
        contours = round_glyph(pen.contours, radius)
        tp = TTGlyphPen(None)
        for c in contours:
            tp.moveTo(c[0])
            for pt in c[1:]:
                tp.lineTo(pt)
            tp.closePath()
        ng = tp.glyph()
        ng.recalcBounds(glyf)
        glyf[name] = ng
        adv, _ = hmtx[name]
        hmtx[name] = (adv, getattr(ng, "xMin", 0))
    # rounded outlines invalidate hinting
    for t in ("fpgm", "prep", "cvt ", "gasp", "hdmx", "LTSH", "VDMX"):
        if t in font:
            del font[t]
    for name in glyf.keys():
        glyf[name].program = None if not hasattr(glyf[name], "program") else glyf[name].program
        if hasattr(glyf[name], "program"):
            from fontTools.ttLib.tables import ttProgram
            glyf[name].program = ttProgram.Program()
            glyf[name].program.fromBytecode(b"")
    # rename (OFL: modified versions get a distinct name)
    nt = font["name"]
    for rec in list(nt.names):
        if rec.nameID in (16, 17, 21, 22, 25) or rec.nameID >= 256:
            nt.removeNames(nameID=rec.nameID)
    ps = f"{family.replace(' ', '')}-{style.replace(' ', '')}"
    rib = style if style in ("Regular", "Bold", "Italic", "Bold Italic") else "Regular"
    for nid, val in {1: family, 2: rib, 3: f"{ps};lynndotpy-rounded", 4: f"{family} {style}",
                     6: ps,
                     5: f"Version 1.0; rounded derivative of {source}"}.items():
        nt.setName(val, nid, 3, 1, 0x409)
        nt.setName(val, nid, 1, 0, 0)
    font["OS/2"].usWeightClass = int(weight)
    for t in ("STAT", "fvar", "avar", "gvar", "HVAR", "MVAR"):
        if t in font:
            del font[t]
    font.save(out_stem + ".ttf")

    # subset to Latin + common punctuation/symbols, woff2
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    sub = subset.Subsetter(opts)
    f2 = TTFont(out_stem + ".ttf")
    sub.populate(unicodes=list(range(0x20, 0x250)) + list(range(0x2000, 0x2070)) +
                 [0x20AC, 0x2122, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x2026, 0xFEFF])
    sub.subset(f2)
    f2.flavor = "woff2"
    f2.save(out_stem + ".woff2")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]), *sys.argv[4:7])
