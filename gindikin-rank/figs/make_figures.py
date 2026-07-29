"""
Figure generation for 'The Gindikin gamma, continued in its rank'.

Renders through matplotlib's PGF backend driving LuaLaTeX with the same
fonts as the document body (Libertinus Serif / Libertinus Math), so glyphs,
weights and sizes match the surrounding text exactly. Output is vector PDF.
"""
import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch

# ----------------------------------------------------------------------
# Global style: no matplotlib defaults survive.
# Body text is 11pt; captions/labels sit at 9pt, tick labels at 8.5pt.
# ----------------------------------------------------------------------
BODY = 11.0
LABEL = 9.0
TICK = 8.5

matplotlib.rcParams.update({
    "pgf.texsystem": "lualatex",
    "pgf.rcfonts": False,
    "pgf.preamble": (
        r"\usepackage{fontspec}"
        r"\setmainfont{Libertinus Serif}"
        r"\usepackage{unicode-math}"
        r"\setmathfont{Libertinus Math}"
        r"\pagestyle{empty}"
    ),
    "font.family": "serif",
    "font.size": LABEL,
    "axes.labelsize": LABEL,
    "axes.titlesize": LABEL,
    "xtick.labelsize": TICK,
    "ytick.labelsize": TICK,
    "legend.fontsize": TICK,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 3.0,
    "ytick.major.size": 3.0,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "lines.linewidth": 1.0,
    "lines.solid_capstyle": "round",
    "legend.frameon": False,
    "legend.handlelength": 1.6,
    "legend.handletextpad": 0.6,
    "legend.borderpad": 0.0,
    "legend.labelspacing": 0.4,
    "savefig.bbox": None,
    "figure.facecolor": "none",
    "axes.facecolor": "none",
})

INK = "#1A1A1A"      # primary stroke, matches body text colour
MUTE = "#8A8578"     # secondary/guide strokes
ACCENT = "#6B5B3E"   # emphasis (cut line, obstruction)

TEXTWIDTH = 6.267    # inches = 452.97pt, the document text block exactly


def _bare_axis(ax):
    """Strip every spine and tick except a single bottom axis."""
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.tick_params(axis="x", colors=INK, labelcolor=INK)
    ax.set_yticks([])


# ======================================================================
# Figure 1 - the cocycle as an interval split
# ======================================================================
def figure_one(path):
    fig, ax = plt.subplots(figsize=(TEXTWIDTH, 1.95), layout="constrained")

    n = 6                      # six marked gamma arguments
    xs = list(range(n))
    cut = 2.5                  # the cut sits between index 2 and 3

    ax.set_xlim(-0.62, n - 1 + 0.62)
    ax.set_ylim(-1.22, 1.30)

    # the argument axis
    ax.plot([-0.5, n - 0.5], [0, 0], color=INK, lw=0.9, zorder=2)
    for x in xs:
        ax.plot([x, x], [-0.075, 0.075], color=INK, lw=0.9, zorder=3)

    labels = [r"$s$", r"$s-h$", r"$s-(r-1)h$",
              r"$s-rh$", r"$\cdots$", r"$s-(r+q-1)h$"]
    for x, lab in zip(xs, labels):
        ax.text(x, -0.20, lab, ha="center", va="top",
                fontsize=TICK, color=INK)

    # the cut
    ax.plot([cut, cut], [-0.95, 1.02], color=ACCENT, lw=0.7,
            ls=(0, (2.4, 2.0)), zorder=1)
    ax.text(cut, 1.09, "cut", ha="center", va="bottom",
            fontsize=TICK, color=ACCENT, style="italic")

    def brace(x0, x1, y, label, below=False):
        """A square brace spanning [x0,x1] at height y."""
        tip = -0.13 if below else 0.13
        ax.plot([x0, x0, x1, x1], [y, y + tip, y + tip, y],
                color=INK, lw=0.75, solid_joinstyle="miter", zorder=3)
        ax.text((x0 + x1) / 2, y + tip + (-0.10 if below else 0.08),
                label, ha="center", va="top" if below else "bottom",
                fontsize=LABEL, color=INK)

    brace(-0.16, 2.16, 0.30, r"$\mathcal{G}_h(r,s)$")
    brace(2.84, 5.16, 0.30, r"$\mathcal{G}_h(q,\,s-rh)$")
    brace(-0.16, 5.16, -0.62,
          r"$\mathcal{G}_h(r+q,\,s)\times(2\pi)^{-hrq}$", below=True)

    _bare_axis(ax)
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks([])
    ax.set_xlabel(r"descending $\Gamma$-argument, step $h$",
                  fontsize=LABEL, color=INK, labelpad=26)

    fig.savefig(path)
    plt.close(fig)


# ======================================================================
# Figure 2 - termination as divisor cancellation
# ======================================================================
def figure_two(path):
    fig, ax = plt.subplots(figsize=(TEXTWIDTH, 2.35), layout="constrained")

    lo, hi = -4.75, 3.35
    rows = {"int": 1.0, "frac": 0.0}

    ax.set_xlim(lo - 0.15, hi + 0.75)
    ax.set_ylim(-0.72, 1.62)

    for y in rows.values():
        ax.plot([lo, hi], [y, y], color=INK, lw=0.9, zorder=2)
        ax.annotate("", xy=(hi + 0.42, y), xytext=(hi, y),
                    arrowprops=dict(arrowstyle="-|>", color=INK,
                                    lw=0.9, mutation_scale=8))

    # ---- integer rank r = 3 : lattices coincide, tails cancel ----
    y = rows["int"]
    poles_i = [-1, -2, -3, -4]          # s = -h, -2h, ...
    zeros_i = [0, 1, 2]                 # surviving zeros
    canc_i = [-1, -2, -3, -4]           # zeros that meet poles
    for x in poles_i:
        ax.plot(x, y, marker="o", ms=5.0, mfc="none", mec=INK,
                mew=0.9, zorder=4)
    for x in canc_i:
        ax.plot([x - 0.17, x + 0.17], [y - 0.17, y + 0.17],
                color=ACCENT, lw=0.9, zorder=5)
    for x in zeros_i:
        ax.plot(x, y, marker="o", ms=5.0, mfc=INK, mec=INK,
                mew=0.9, zorder=4)

    # ---- non-integer rank r = 3/2 : lattices interleave ----
    y = rows["frac"]
    poles_f = [-1, -2, -3, -4]
    zeros_f = [0.5, -0.5, -1.5, -2.5, -3.5]
    for x in poles_f:
        ax.plot(x, y, marker="o", ms=5.0, mfc="none", mec=INK,
                mew=0.9, zorder=4)
    for x in zeros_f:
        ax.plot(x, y, marker="o", ms=5.0, mfc=INK, mec=INK,
                mew=0.9, zorder=4)

    ax.text(1.15, rows["int"] + 0.26,
            r"tails cancel; $3$ zeros survive",
            ha="center", va="bottom", fontsize=TICK, color=INK)
    ax.text(-1.75, rows["frac"] - 0.26,
            r"tails interleave; nothing cancels",
            ha="center", va="top", fontsize=TICK, color=INK)

    # x ticks in units of the step h
    ticks = [-4, -3, -2, -1, 0, 1, 2, 3]
    ax.set_xticks(ticks)
    ax.set_xticklabels([r"$-4h$", r"$-3h$", r"$-2h$", r"$-h$",
                        r"$0$", r"$h$", r"$2h$", r"$3h$"])
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.spines["bottom"].set_position(("data", -0.72))
    ax.tick_params(axis="x", colors=INK, labelcolor=INK)
    ax.set_yticks([rows["int"], rows["frac"]])
    ax.set_yticklabels([r"$r=3$", r"$r=\tfrac{3}{2}$"])
    ax.tick_params(axis="y", length=0, pad=4, labelcolor=INK)
    ax.set_ylabel(r"formal rank", fontsize=LABEL, color=INK, labelpad=6)
    ax.set_xlabel(r"$s$", fontsize=LABEL, color=INK, labelpad=2)

    handles = [
        Line2D([], [], marker="o", ls="none", ms=5.0, mfc="none",
               mec=INK, mew=0.9, label=r"pole of $R_{r,h}$"),
        Line2D([], [], marker="o", ls="none", ms=5.0, mfc=INK,
               mec=INK, mew=0.9, label=r"zero of $R_{r,h}$"),
        Line2D([], [], color=ACCENT, lw=0.9, label=r"cancellation"),
    ]
    ax.legend(handles=handles, loc="upper right",
              bbox_to_anchor=(1.005, 1.13), ncol=3,
              columnspacing=1.3, fontsize=TICK, labelcolor=INK)

    fig.savefig(path)
    plt.close(fig)


# ======================================================================
# Figure 3 - positivity loci
# ======================================================================
def figure_three(path):
    fig, ax = plt.subplots(figsize=(TEXTWIDTH, 2.95), layout="constrained")

    lo, hi = -0.7, 11.6
    # (label, isolated points, closed intervals, ray start or None, is_integer_control)
    rows = [
        (r"$(2,8)$",              [0.0],           [],                        4.0,  True),
        (r"$(3,8)$",              [0.0, 4.0],      [],                        8.0,  True),
        (r"$(\tfrac{3}{2},2)$",   [0.0],           [(1.0, 2.0)],              None, False),
        (r"$(\tfrac{3}{2},4)$",   [0.0],           [(2.0, 4.0)],              None, False),
        (r"$(\tfrac{3}{2},6)$",   [0.0, 3.0, 6.0], [(4.0, 5.0)],              None, False),
        (r"$(\tfrac{3}{2},8)$",   [0.0, 8.0],      [(4.0, 7.0)],              None, False),
    ]

    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.95, len(rows) - 0.30)

    for i, (lab, pts, ivals, ray, integer) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([lo + 0.3, hi - 0.9], [y, y], color=MUTE, lw=0.5, zorder=1)
        col = MUTE if integer else INK
        for a, b in ivals:
            ax.plot([a, b], [y, y], color=col, lw=2.6,
                    solid_capstyle="butt", zorder=3)
            for e in (a, b):
                ax.plot(e, y, marker="o", ms=4.4, mfc=col, mec=col, zorder=4)
        if ray is not None:
            ax.plot([ray, hi - 1.0], [y, y], color=col, lw=2.6,
                    solid_capstyle="butt", zorder=3)
            ax.plot(ray, y, marker="o", ms=4.4, mfc=col, mec=col, zorder=4)
            ax.annotate("", xy=(hi - 0.45, y), xytext=(hi - 1.0, y),
                        arrowprops=dict(arrowstyle="-|>", color=col,
                                        lw=1.3, mutation_scale=9))
        for p in pts:
            ax.plot(p, y, marker="o", ms=4.4, mfc=col, mec=col, zorder=4)

    for x in (0, 1, 2, 3, 4, 5, 6, 7, 8):
        ax.plot([x, x], [-0.60, len(rows) - 0.62], color=MUTE,
                lw=0.4, ls=(0, (1.6, 2.2)), zorder=0)

    ax.text(9.6, 4.5, "integer rank:", fontsize=TICK, color=MUTE,
            ha="center", va="center")
    ax.text(9.6, 4.16, "unbounded ray", fontsize=TICK, color=MUTE,
            ha="center", va="center")
    ax.text(9.7, 1.5, "fractional rank:", fontsize=TICK, color=ACCENT,
            ha="center", va="center")
    ax.text(9.7, 1.16, "bounded band", fontsize=TICK, color=ACCENT,
            ha="center", va="center")

    ax.set_yticks([len(rows) - 1 - i for i in range(len(rows))])
    ax.set_yticklabels([r[0] for r in rows])
    ax.tick_params(axis="y", length=0, pad=3, labelcolor=INK)
    ax.set_ylabel(r"$(r,d)$", fontsize=LABEL, color=INK, labelpad=6)
    ax.set_xticks([0, 1, 2, 3, 4, 5, 6, 7, 8, 10])
    ax.set_xticklabels([r"$0$", r"$1$", r"$2$", r"$3$", r"$4$", r"$5$",
                        r"$6$", r"$7$", r"$8$", r"$10$"])
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.spines["bottom"].set_position(("data", -0.62))
    ax.tick_params(axis="x", colors=INK, labelcolor=INK)
    ax.set_xlabel(r"Wallach parameter $s$", fontsize=LABEL,
                  color=INK, labelpad=2)

    fig.savefig(path)
    plt.close(fig)


if __name__ == "__main__":
    figure_one("fig1-cocycle-split.pdf")
    figure_two("fig2-divisor-cancellation.pdf")
    figure_three("fig3-positivity-loci.pdf")
    print("wrote fig1, fig2, fig3")
