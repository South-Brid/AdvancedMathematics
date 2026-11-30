"""运行本文件，重绘第二课 HTML 中的五幅函数图。"""

import base64
import io
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


LESSON = Path(__file__).with_name("第二课 函数.html")
PAPER, INK, CLAY, BROWN = "#f4efe6", "#302c28", "#a64f38", "#685342"


def point(ax, x, y, closed):
    ax.plot(x, y, "o", ms=5, mfc=CLAY if closed else PAPER, mec=CLAY, zorder=4)


def draw(kind):
    if kind == "trig":
        fig, axes = plt.subplots(2, 2, figsize=(6.2, 4.5), layout="constrained")
        unit = np.linspace(-1, 1, 401)
        real = np.linspace(-5, 5, 401)
        curves = [
            ("arcsin", unit, np.arcsin(unit), True),
            ("arccos", unit, np.arccos(unit), True),
            ("arctan", real, np.arctan(real), False),
            ("arccot", real, np.pi / 2 - np.arctan(real), False),
        ]
        for ax, (name, x, y, finite) in zip(axes.flat, curves):
            ax.set_facecolor(PAPER)
            ax.set_title(f"{name} x", color=INK, fontsize=12)
            ax.spines[["top", "right"]].set_visible(False)
            ax.axhline(0, color="#958575", lw=0.7)
            ax.axvline(0, color="#958575", lw=0.7)
            ax.plot(x, y, color=CLAY, lw=2)
            if finite:
                ax.plot(x[[0, -1]], y[[0, -1]], "o", ms=4, color=CLAY)
            else:
                for limit in ((-np.pi / 2, np.pi / 2) if name == "arctan" else (0, np.pi)):
                    ax.axhline(limit, ls=":", color=BROWN)
            symmetric = name in ("arcsin", "arctan")
            ticks = [-np.pi / 2, 0, np.pi / 2] if symmetric else [0, np.pi / 2, np.pi]
            labels = ["−π/2", "0", "π/2"] if symmetric else ["0", "π/2", "π"]
            ax.set_yticks(ticks, labels)
            ax.set_xticks([-1, 0, 1] if finite else [-4, 0, 4])
        return encode(fig)
    fig, ax = plt.subplots(figsize=(3.6, 2.5), layout="constrained")
    ax.set_facecolor(PAPER)
    for name in ("top", "right"):
        ax.spines[name].set_visible(False)
    for name in ("bottom", "left"):
        ax.spines[name].set_position("zero")
        ax.spines[name].set_color("#958575")
    ax.tick_params(colors=INK, labelsize=9, length=3)
    ax.set_axisbelow(True)
    ax.grid(color="#ded4c7", linewidth=0.55)
    if kind in ("sign", "absolute", "floor"):
        ax.set(xlim=(-3.3, 3.3), ylim=(-3.3, 3.4), xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, -1, 1, 2, 3])
        if kind == "sign":
            ax.hlines([-1, 1], [-3.3, 0], [0, 3.3], color=CLAY, lw=2)
            for y in (-1, 0, 1):
                point(ax, 0, y, y == 0)
        elif kind == "absolute":
            ax.plot([-3.3, 0, 3.3], [3.3, 0, 3.3], color=CLAY, lw=2)
        else:
            for n in range(-3, 4):
                ax.hlines(n, n, n + 1, color=CLAY, lw=2)
                point(ax, n, n, True)
                point(ax, n + 1, n, False)
    else:
        ax.set_aspect("equal", adjustable="box")
        if kind == "root":
            limits = (-0.5, 4.5)
            x = np.linspace(0, 4.5, 400)
            y = np.sqrt(x)
            labels = (r"$y=\sqrt{x}$", r"$y=x^2,\ x\geq0$")
        else:
            limits = (-2, 3.5)
            x = np.linspace(-2.2, 1.4, 400)
            y = np.exp(x)
            labels = (r"$y=e^x$", r"$y=\ln x$")
        ax.set(xlim=limits, ylim=limits)
        ax.plot(limits, limits, ":", color="#958575", label="$y=x$")
        ax.plot(x, y, color=CLAY, lw=2, label=labels[0])
        ax.plot(y, x, "--", color=BROWN, lw=2, label=labels[1])
        ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False, fontsize=9)
    return encode(fig)


def encode(fig):
    image = io.BytesIO()
    fig.savefig(image, format="svg", facecolor=PAPER, metadata={"Date": None})
    plt.close(fig)
    return base64.b64encode(image.getvalue()).decode("ascii")


def main():
    matplotlib.rcParams["svg.hashsalt"] = "lesson-two"
    html = LESSON.read_bytes().decode("utf-8")
    for kind in ("sign", "absolute", "floor", "root", "log", "trig"):
        pattern = rf'(<img data-plot="{kind}" src=")[^"]*(")'
        data = "data:image/svg+xml;base64," + draw(kind)
        html, count = re.subn(pattern, lambda m: m[1] + data + m[2], html)
        if count != 1:
            raise ValueError(f"Expected one plot for {kind}, found {count}")
    LESSON.write_bytes(html.encode("utf-8"))


if __name__ == "__main__":
    main()
