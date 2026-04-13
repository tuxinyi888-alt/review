"""
Mechanistic summary figure: carprofen action vs. study observations.
Publication-style schematic for an undergraduate research report.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D

# ---- Style ---------------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#222222",
    "axes.linewidth": 0.8,
    "savefig.facecolor": "white",
})

INK        = "#1a1a1a"   # near-black text/lines
GREY_DARK  = "#555555"
GREY_MID   = "#888888"
GREY_LIGHT = "#d9d9d9"
ACCENT     = "#2e7d4f"   # muted green (single accent)
FADED_BG   = "#f2f2f2"

# ---- Figure --------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10.5, 7.2), dpi=200)
ax.set_xlim(0, 100)
ax.set_ylim(0, 72)
ax.axis("off")

# Title & subtitle
ax.text(50, 70,
        "Mechanistic summary of carprofen action and study findings",
        ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
ax.text(50, 66.5,
        "Upstream pharmacological activity was observed, but downstream immune "
        "effects were limited in the current MDM model",
        ha="center", va="center", fontsize=9.5, style="italic", color=GREY_DARK)

# Divider between the two sections
ax.plot([6, 94], [37.5, 37.5], color=GREY_LIGHT, lw=0.9, linestyle="-")

# Section labels (left margin)
ax.text(6, 60.5, "Proposed mechanism",
        ha="left", va="center", fontsize=11, fontweight="bold", color=INK)
ax.text(6, 31.5, "Observed in this study",
        ha="left", va="center", fontsize=11, fontweight="bold", color=INK)


# ---- Helpers -------------------------------------------------------------
def box(xc, yc, w, h, text, *, fill="white", edge=INK, lw=1.1,
        fontsize=9.5, fontweight="normal", textcolor=INK, style="round",
        linestyle="-"):
    pad = 0.02
    bb = FancyBboxPatch(
        (xc - w / 2, yc - h / 2), w, h,
        boxstyle=f"round,pad={pad},rounding_size=0.6",
        linewidth=lw, edgecolor=edge, facecolor=fill, linestyle=linestyle,
    )
    ax.add_patch(bb)
    ax.text(xc, yc, text, ha="center", va="center",
            fontsize=fontsize, fontweight=fontweight, color=textcolor)


def arrow(x1, y1, x2, y2, *, color=INK, lw=1.2, style="->", mutation=14):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        arrowstyle=style, color=color, lw=lw,
                        mutation_scale=mutation,
                        shrinkA=2, shrinkB=2)
    ax.add_patch(a)


# ===========================================================================
# SECTION 1 : PROPOSED MECHANISM  (top)
# ===========================================================================
row_y = 54  # main pathway row
bw, bh = 14, 5.4

# Main upstream pathway
box(12,  row_y, bw, bh, "Carprofen",               fontweight="bold")
box(30,  row_y, bw, bh, "COX\ninhibition")
box(48,  row_y, bw, bh, "\u2193 PGE\u2082")
box(68,  row_y, bw + 2, bh + 0.8,
    "Expected change in\nmacrophage response",
    fill="#fafafa")

arrow(12 + bw / 2, row_y, 30 - bw / 2, row_y)
arrow(30 + bw / 2, row_y, 48 - bw / 2, row_y)
arrow(48 + bw / 2, row_y, 68 - (bw + 2) / 2, row_y)

# Branching downstream expected consequences (right side)
branch_x = 87
expected_items = [
    (60.5, "Altered TNF-\u03b1 / IL-6"),
    (54.0, "\u2191 mature IL-1\u03b2 release"),
    (47.5, "\u2193 mycobacterial growth"),
]
# trunk line from the "expected change" box to branch column
trunk_x_start = 68 + (bw + 2) / 2
ax.plot([trunk_x_start, branch_x - 9], [row_y, row_y],
        color=GREY_DARK, lw=1.0)
ax.plot([branch_x - 9, branch_x - 9],
        [expected_items[0][0], expected_items[-1][0]],
        color=GREY_DARK, lw=1.0)

for y, label in expected_items:
    ax.plot([branch_x - 9, branch_x - 6.2], [y, y],
            color=GREY_DARK, lw=1.0)
    arrow(branch_x - 6.2, y, branch_x - 5.6, y,
          color=GREY_DARK, lw=1.0, mutation=10)
    ax.text(branch_x - 5.2, y, label, ha="left", va="center",
            fontsize=9, color=INK)

# Small caption for section 1
ax.text(50, 41.5,
        "Hypothesised pathway: upstream COX blockade \u2192 reduced PGE\u2082 "
        "\u2192 modulated macrophage immunity",
        ha="center", va="center", fontsize=8.8, style="italic", color=GREY_DARK)


# ===========================================================================
# SECTION 2 : OBSERVED IN THIS STUDY  (bottom)
# ===========================================================================
# Five finding rows laid out as compact cards in two columns
card_w, card_h = 40, 5.2
left_x, right_x = 27, 72
rows_y = [25.5, 18.5, 11.5]  # three rows

# Row 1
# (left) PGE2 reduced – accent / check
box(left_x, rows_y[0], card_w, card_h,
    "", fill="white", edge=ACCENT, lw=1.4)
ax.text(left_x - card_w / 2 + 2.2, rows_y[0], "\u2713",
        ha="left", va="center", fontsize=16, fontweight="bold",
        color=ACCENT)
ax.text(left_x - card_w / 2 + 6.0, rows_y[0] + 0.9,
        "PGE\u2082 clearly reduced",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=INK)
ax.text(left_x - card_w / 2 + 6.0, rows_y[0] - 1.2,
        "at 1\u201310 \u00b5g/mL carprofen",
        ha="left", va="center", fontsize=8.6, color=GREY_DARK)

# (right) TNF-a / IL-6 – neutral
box(right_x, rows_y[0], card_w, card_h,
    "", fill="white", edge=GREY_DARK, lw=1.0)
ax.text(right_x - card_w / 2 + 2.5, rows_y[0], "\u2014",
        ha="left", va="center", fontsize=14, fontweight="bold",
        color=GREY_DARK)
ax.text(right_x - card_w / 2 + 6.0, rows_y[0] + 0.9,
        "TNF-\u03b1 and IL-6",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=INK)
ax.text(right_x - card_w / 2 + 6.0, rows_y[0] - 1.2,
        "no consistent change",
        ha="left", va="center", fontsize=8.6, color=GREY_DARK)

# Row 2
# (left) mature IL-1b – dashed / faded box
box(left_x, rows_y[1], card_w, card_h,
    "", fill=FADED_BG, edge=GREY_MID, lw=1.0, linestyle=(0, (3, 2)))
ax.text(left_x - card_w / 2 + 2.5, rows_y[1], "\u25CB",
        ha="left", va="center", fontsize=12, color=GREY_MID)
ax.text(left_x - card_w / 2 + 6.0, rows_y[1] + 0.9,
        "Mature IL-1\u03b2",
        ha="left", va="center", fontsize=9.8, fontweight="bold",
        color=GREY_DARK)
ax.text(left_x - card_w / 2 + 6.0, rows_y[1] - 1.2,
        "near detection limit",
        ha="left", va="center", fontsize=8.6, color=GREY_DARK)

# (right) intracellular BCG – neutral
box(right_x, rows_y[1], card_w, card_h,
    "", fill="white", edge=GREY_DARK, lw=1.0)
ax.text(right_x - card_w / 2 + 2.5, rows_y[1], "\u2014",
        ha="left", va="center", fontsize=14, fontweight="bold",
        color=GREY_DARK)
ax.text(right_x - card_w / 2 + 6.0, rows_y[1] + 0.9,
        "Intracellular BCG",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=INK)
ax.text(right_x - card_w / 2 + 6.0, rows_y[1] - 1.2,
        "no clear reduction",
        ha="left", va="center", fontsize=8.6, color=GREY_DARK)

# Row 3 – wide card spanning both columns
wide_w = card_w * 2 + 5
box(50, rows_y[2], wide_w, card_h,
    "", fill="white", edge=GREY_DARK, lw=1.0)
ax.text(50 - wide_w / 2 + 2.5, rows_y[2], "(\u2193?)",
        ha="left", va="center", fontsize=10, color=GREY_DARK)
ax.text(50 - wide_w / 2 + 8.5, rows_y[2] + 0.9,
        "Extracellular BCG fold change",
        ha="left", va="center", fontsize=9.8, fontweight="bold", color=INK)
ax.text(50 - wide_w / 2 + 8.5, rows_y[2] - 1.2,
        "possible reduction at high inoculum + high carprofen concentration",
        ha="left", va="center", fontsize=8.6, color=GREY_DARK)

# Interpretation note
ax.text(50, 4.6,
        "Upstream effect confirmed (PGE\u2082 \u2193) \u2014 downstream immune "
        "phenotype not clearly observed in this MDM model",
        ha="center", va="center", fontsize=9.2, fontweight="bold", color=INK,
        bbox=dict(boxstyle="round,pad=0.45", fc="#fafafa",
                  ec=GREY_MID, lw=0.9))
ax.text(50, 1.2,
        "IL-1\u03b2 release remained minimal; model may not fully capture this "
        "readout",
        ha="center", va="center", fontsize=8.2, style="italic",
        color=GREY_DARK)

# ---- Inline symbol legend (top-right of Section 2) ----------------------
legend_y = 31.5
legend_items = [
    ("\u2713", ACCENT,     "effect observed"),
    ("\u2014", GREY_DARK,  "no consistent change"),
    ("\u25CB", GREY_MID,   "near detection limit"),
]
lx = 55
for sym, col, lbl in legend_items:
    ax.text(lx, legend_y, sym, ha="left", va="center",
            fontsize=11, fontweight="bold", color=col)
    ax.text(lx + 1.8, legend_y, lbl, ha="left", va="center",
            fontsize=8.2, color=GREY_DARK)
    lx += 14

plt.tight_layout()
fig.savefig("/home/user/review/mechanistic_summary_figure.png",
            dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig("/home/user/review/mechanistic_summary_figure.pdf",
            bbox_inches="tight", facecolor="white")
fig.savefig("/home/user/review/mechanistic_summary_figure.svg",
            bbox_inches="tight", facecolor="white")
print("Saved: mechanistic_summary_figure.{png,pdf,svg}")
