"""Matplotlib style for arturoee.github.io plots.

Matches the website: Exposure / Exposure Italic type, near-black ink on
white, no chart junk. Figures are sized to the write-up column (~570 px
wide) so text renders at the same size as the body copy when the SVG is
shown at its natural width, and scales with it on narrower screens.

Usage:
    from site_style import use, save, INK, ACCENT, MUTED
    fig, ax = use()            # new figure with the site style applied
    ax.plot(x, y)
    save(fig, "my-plot")       # -> images/plots/my-plot.svg
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent.parent
FONT_SRC = ROOT / "fonts"
FONT_CACHE = Path(__file__).resolve().parent / ".fonts"   # generated, git-ignored
OUT_DIR = ROOT / "images" / "plots"

# ---- palette (from style.css) -------------------------------------------
INK = "#1c1c1c"        # --ink: text, axes, primary series
ACCENT = "#3c9fbe"     # secondary series / highlights
NAVY = "#14146e"       # --link-blue: third series
RED = "#c2473d"        # warm counterpart to ACCENT (e.g. increasing vs decreasing)
MUTED = "#9a9a96"      # reference lines, de-emphasised series
RULE = "#e6e6e3"       # gridlines (barely there)
PAPER = "#ffffff"      # --paper
CYCLE = [INK, ACCENT, NAVY, MUTED]

# ---- sizes (CSS px -> pt at 96 dpi: pt = px * 0.75) -----------------------
COLUMN_PX = 570                    # write-up column width on desktop
BODY_PT = 15.5 * 0.75              # body copy, 15.5px
SMALL_PT = 13.5 * 0.75             # captions / author lines, 13.5px


def _build_font(prefix: str, family: str) -> Path:
    """Merge the per-unicode-range .woff2 subsets into one TTF matplotlib can read."""
    out = FONT_CACHE / f"{prefix}.ttf"
    if out.exists():
        return out
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont

    def static(src):
        f = TTFont(src)
        f.flavor = None
        if "fvar" in f:  # pin the variable font at its default (regular) instance
            f = instantiateVariableFont(f, {}, inplace=False)
        return f

    FONT_CACHE.mkdir(exist_ok=True)
    srcs = sorted(FONT_SRC.glob(f"{prefix}-*.woff2"))
    base = static(srcs[0])                    # subset 1 = ASCII, keeps its kerning
    order = base.getGlyphOrder()
    glyf, hmtx = base["glyf"], base["hmtx"]
    cmap = {}
    for sub in base["cmap"].tables:
        if sub.isUnicode():
            cmap.update(sub.cmap)

    # copy every glyph from the other subsets in, renamed so names can't collide
    for n, src in enumerate(srcs[1:], start=2):
        f = static(src)
        rename = {g: f"{g}.s{n}" for g in f.getGlyphOrder() if g != ".notdef"}
        for old, new in rename.items():
            g = f["glyf"][old]
            if g.isComposite():
                for c in g.components:
                    c.glyphName = rename.get(c.glyphName, c.glyphName)
            glyf.glyphs[new] = g
            hmtx.metrics[new] = f["hmtx"].metrics[old]
            order.append(new)
        for sub in f["cmap"].tables:
            if sub.isUnicode():
                for cp, g in sub.cmap.items():
                    cmap.setdefault(cp, rename.get(g, g))

    base.setGlyphOrder(order)
    glyf.glyphOrder = order
    base["maxp"].numGlyphs = len(order)
    base["post"].formatType = 3.0             # don't store glyph names
    from fontTools.ttLib.tables._c_m_a_p import cmap_format_4, cmap_format_12
    tables = []
    for cls, fmt, pid, eid in [(cmap_format_4, 4, 3, 1), (cmap_format_12, 12, 3, 10)]:
        t = cls(fmt)
        t.platformID, t.platEncID, t.language = pid, eid, 0
        t.cmap = dict(cmap) if fmt == 12 else {k: v for k, v in cmap.items() if k <= 0xFFFF}
        tables.append(t)
    base["cmap"].tables = tables
    for rec in base["name"].names:            # clean family name for matplotlib
        if rec.nameID in (1, 4, 16):
            rec.string = family
    if "STAT" in base:                        # variable-font metadata, no longer valid
        del base["STAT"]
    base.save(out)
    return out


def _register_fonts():
    for prefix, family in [("exposure-regular", "Exposure"),
                           ("exposure-italic", "Exposure Italic")]:
        font_manager.fontManager.addfont(str(_build_font(prefix, family)))


def apply():
    """Apply the site rcParams globally."""
    _register_fonts()
    mpl.rcParams.update({
        # type
        "font.family": "Exposure",
        "font.size": BODY_PT,
        "axes.labelsize": BODY_PT,
        "xtick.labelsize": SMALL_PT,
        "ytick.labelsize": SMALL_PT,
        "legend.fontsize": SMALL_PT,
        "axes.titlesize": BODY_PT,
        "axes.titlelocation": "left",
        "axes.titleweight": "normal",
        "axes.unicode_minus": False,          # Exposure has no U+2212; use a hyphen
        "mathtext.fontset": "custom",
        "mathtext.rm": "Exposure",
        "mathtext.it": "Exposure Italic",
        "mathtext.bf": "Exposure",
        "mathtext.default": "it",
        # colour
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "axes.prop_cycle": mpl.cycler(color=CYCLE),
        # frame: bottom axis only, hairline; the y grid does the rest
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 3,
        "ytick.major.size": 0,
        "ytick.major.pad": 6,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.minor.visible": False,
        "ytick.minor.visible": False,
        "axes.labelpad": 6,
        # faint horizontal grid only
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": RULE,
        "grid.linewidth": 0.6,
        "axes.axisbelow": True,
        # lines
        "lines.linewidth": 1.4,
        "lines.solid_capstyle": "round",
        # legend: no box
        "legend.frameon": False,
        "legend.handlelength": 1.6,
        # output: text as paths so the font travels with the SVG
        "svg.fonttype": "path",
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.05,
        "savefig.transparent": False,
    })


def use(aspect=0.6, **subplot_kw):
    """Apply the style and return (fig, ax) sized to the write-up column."""
    apply()
    w = COLUMN_PX / 96
    return plt.subplots(figsize=(w, w * aspect), **subplot_kw)


def plain_log_ticks(axis):
    """Label a log axis 0.1, 1, 10, 100 instead of 10^-1 ... (Exposure has no U+2212 minus)."""
    from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
    axis.set_major_locator(LogLocator(base=10))
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    axis.set_minor_formatter(NullFormatter())


def save(fig, name, fmt="svg"):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{name}.{fmt}"
    fig.savefig(path, metadata={"Date": None} if fmt == "svg" else None)
    return path
