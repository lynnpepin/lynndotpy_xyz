"""Convert a TrueType-outline font (.ttf) to a CFF-outline OpenType font (.otf).

Used for the downloadable Atkinson Round / Atkinson Round Mono builds: roundfont.py
writes OUT_STEM.ttf (full glyph set) and OUT_STEM.woff2 (web subset); this turns the
.ttf into an .otf with the same glyphs, metrics, names and layout tables.

Outlines are redrawn as Type 2 charstrings, with contours reversed
(TrueType outer contours are clockwise, CFF outer contours counter-clockwise).
Hinting is not carried over (roundfont.py already drops it).

Needs: pip install fonttools

usage: python ttf2otf.py SRC.ttf [DST.otf]
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.reverseContourPen import ReverseContourPen


def ttf_to_otf(src, dst):
    font = TTFont(src)
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    charstrings = {}
    for name in font.getGlyphOrder():
        pen = T2CharStringPen(hmtx[name][0], gs)
        gs[name].draw(ReverseContourPen(pen))  # composites are decomposed by the glyph set
        charstrings[name] = pen.getCharString()

    for tag in ("glyf", "loca", "fpgm", "prep", "cvt ", "gasp", "hdmx", "LTSH", "VDMX"):
        if tag in font:
            del font[tag]
    font.sfntVersion = "OTTO"
    font["maxp"].tableVersion = 0x00005000
    font["post"].formatType = 3.0  # glyph names live in the CFF table

    names = font["name"]
    fb = FontBuilder(font=font)
    fb.setupCFF(
        names.getDebugName(6),
        {
            "FullName": names.getDebugName(4),
            "FamilyName": names.getDebugName(1),
            "Weight": names.getDebugName(2),
            "version": names.getDebugName(5),
        },
        charstrings,
        {},
    )
    font.save(dst)


if __name__ == "__main__":
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + ".otf"
    ttf_to_otf(src, dst)
