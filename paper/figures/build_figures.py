from decimal import Decimal, ROUND_CEILING
from math import pi, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).resolve().parent
COLORS = {
    "blue": "#0072B2",
    "green": "#009E73",
    "orange": "#E69F00",
    "vermillion": "#D55E00",
    "ink": "#263238",
    "muted": "#5B6573",
    "grid": "#D9E0E5",
}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.labelcolor": COLORS["ink"],
        "text.color": COLORS["ink"],
        "xtick.color": COLORS["muted"],
        "ytick.color": COLORS["ink"],
        "mathtext.fontset": "cm",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def argument_map():
    fig, ax = plt.subplots(figsize=(7.4, 2.55))
    ax.set_xlim(0, 7.4)
    ax.set_ylim(0, 2.35)
    ax.axis("off")

    boxes = [
        (0.10, "Branch class", "finite reciprocal\nchannels; centered or\ncausal shifted branch", "#EAF3F8", COLORS["blue"]),
        (1.95, "Normal weights", "$b_{n,x}$ by channel\nand frequency", "#EAF5F1", COLORS["green"]),
        (3.80, "Moment norm", "$\\mathcal{M}$ with norm $\\rho$;\nexact rational reserve", "#FBF4E5", COLORS["orange"]),
        (5.65, "Linear onset", "$k_B T_{\\mathrm{lin}} < C_{21}\\sqrt{\\rho}$", "#F9ECE8", COLORS["vermillion"]),
    ]
    width, y, height = 1.62, 0.48, 1.34
    for x, title, detail, face, edge in boxes:
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                width,
                height,
                boxstyle="round,pad=0.04,rounding_size=0.10",
                linewidth=1.35,
                edgecolor=edge,
                facecolor=face,
            )
        )
        ax.text(
            x + width / 2,
            y + 0.94,
            title,
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color=edge,
        )
        ax.text(
            x + width / 2,
            y + 0.43,
            detail,
            ha="center",
            va="center",
            fontsize=7.7,
            linespacing=1.2,
        )

    for left, right in ((1.76, 1.90), (3.61, 3.75), (5.46, 5.60)):
        ax.add_patch(
            FancyArrowPatch(
                (left, 1.15),
                (right, 1.15),
                arrowstyle="-|>",
                mutation_scale=11,
                linewidth=1.2,
                color=COLORS["muted"],
            )
        )

    fig.savefig(OUT / "argument-map.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig(OUT / "argument-map.png", dpi=160, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def ceiling_coefficients():
    # Exact coefficients from paper/main.tex, equation eq:overview-coefficients.
    rows = [
        ("First-frequency bound", sqrt(413 / 250) / (2 * pi), COLORS["blue"]),
        ("Twenty-frequency theorem", sqrt(377 / 250) / (2 * pi), COLORS["vermillion"]),
    ]
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    y_values = [1, 0]
    x_min, x_max = 0.18, 0.21
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(-0.58, 1.58)

    for (label, value, color), y_value in zip(rows, y_values):
        ax.plot([x_min, value], [y_value, y_value], color=color, linewidth=2.2, alpha=0.62, zorder=1)
        ax.scatter([value], [y_value], s=58, color=color, edgecolor="white", linewidth=0.8, zorder=2)
        ax.annotate(
            str(Decimal(str(value)).quantize(Decimal("0.00000000001"), rounding=ROUND_CEILING)),
            (value, y_value),
            xytext=(8, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8.2,
            color=COLORS["ink"],
        )

    ax.set_yticks(y_values, [row[0] for row in rows])
    ax.set_xticks([0.18, 0.19, 0.20, 0.21])
    ax.set_xlabel("Bound coefficient at $\\rho=1$")
    ax.grid(axis="x", color=COLORS["grid"], linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(COLORS["grid"])
    ax.tick_params(axis="y", length=0, pad=8)
    ax.tick_params(axis="x", length=0, pad=6)

    fig.tight_layout()
    fig.savefig(OUT / "ceiling-coefficients.pdf", bbox_inches="tight", pad_inches=0.08)
    fig.savefig(OUT / "ceiling-coefficients.png", dpi=160, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    argument_map()
    ceiling_coefficients()
